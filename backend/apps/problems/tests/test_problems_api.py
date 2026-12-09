"""
API and unit tests for coding problems, filtering, test cases, and admin controls.
"""
import importlib

import pytest
from django.apps import apps as django_apps
from django.urls import reverse
from rest_framework.test import APIClient

from apps.accounts.services.auth_services import user_generate_tokens, user_register
from apps.problems.models import Category, Chapter, Problem, Tag, TestCase
from apps.problems.selectors.problem_selectors import problem_list
from apps.progress.models import UserProgress
from apps.submissions.engine.dev_engine import DevFallbackEngine
from apps.submissions.engine.judge0 import Judge0Engine
from apps.submissions.models import Submission, SubmissionStatus
from apps.submissions.tasks import evaluate_submission_task


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def admin_client(db):
    client = APIClient()
    admin_user = user_register(
        username="testadmin",
        email="admin@test.local",
        password="AdminPassword123!",
        display_name="Admin",
        is_active=True
    )
    admin_user.is_staff = True
    admin_user.save(update_fields=['is_staff'])

    access_token, _ = user_generate_tokens(user=admin_user)
    client.cookies['access_token'] = access_token
    return client


@pytest.fixture
def student_client(db):
    client = APIClient()
    student_user = user_register(
        username="teststudent",
        email="student@test.local",
        password="StudentPassword123!",
        display_name="Student",
        is_active=True
    )
    access_token, _ = user_generate_tokens(user=student_user)
    client.cookies['access_token'] = access_token
    return client


@pytest.fixture
def setup_problem(db):
    cat = Category.objects.create(name="Binary Search", slug="binary-search")
    tag = Tag.objects.create(name="Divide & Conquer", slug="divide-conquer")

    prob = Problem.objects.create(
        title="Find Target Index",
        slug="find-target-index",
        description="Search for target in sorted array.",
        difficulty="easy",
        challenge_level=1,
        category=cat,
        xp_reward=50,
        starter_code="// code",
        is_published=True
    )
    prob.tags.add(tag)

    sample_case = TestCase.objects.create(
        problem=prob,
        input_data="1 2 3\n2",
        expected_output="1",
        is_sample=True,
        order=1
    )
    hidden_case = TestCase.objects.create(
        problem=prob,
        input_data="1 2 3\n99",
        expected_output="-1",
        is_sample=False,
        order=2
    )

    return prob, cat, tag, sample_case, hidden_case


@pytest.mark.django_db
class TestProblemsAPI:
    def test_list_published_problems(self, api_client, setup_problem):
        prob, _, _, _, _ = setup_problem
        # Create an unpublished problem
        Problem.objects.create(
            title="Secret Draft",
            slug="secret-draft",
            description="Draft",
            difficulty="hard",
            challenge_level=5,
            category=prob.category,
            is_published=False
        )

        url = reverse('problem-list')
        response = api_client.get(url)
        assert response.status_code == 200
        slugs = [p['slug'] for p in response.data['results']]
        assert "find-target-index" in slugs
        assert "secret-draft" not in slugs

    def test_filter_by_difficulty(self, api_client, setup_problem):
        url = reverse('problem-list')
        response = api_client.get(url, {'difficulty': 'easy'})
        assert response.status_code == 200
        for p in response.data['results']:
            assert p['difficulty'] == 'easy'

    def test_filter_by_category_slug(self, api_client, setup_problem):
        url = reverse('problem-list')
        response = api_client.get(url, {'category': 'binary-search'})
        assert response.status_code == 200
        assert len(response.data['results']) >= 1
        assert response.data['results'][0]['category']['slug'] == 'binary-search'

    def test_search_by_keyword(self, api_client, setup_problem):
        url = reverse('problem-list')
        response = api_client.get(url, {'search': 'Target Index'})
        assert response.status_code == 200
        assert len(response.data['results']) >= 1
        assert response.data['results'][0]['slug'] == 'find-target-index'

    def test_public_detail_excludes_hidden_test_cases(self, api_client, setup_problem):
        prob, _, _, sample_case, hidden_case = setup_problem
        url = reverse('problem-detail', kwargs={'slug': prob.slug})
        response = api_client.get(url)
        assert response.status_code == 200
        assert response.data['slug'] == prob.slug

        sample_cases = response.data['sample_test_cases']
        sample_ids = [c['id'] for c in sample_cases]

        # Public response must contain sample case and NOT hidden case
        assert sample_case.id in sample_ids
        assert hidden_case.id not in sample_ids
        assert 'test_cases' not in response.data

    def test_problem_not_found(self, api_client):
        url = reverse('problem-detail', kwargs={'slug': 'non-existent-problem'})
        response = api_client.get(url)
        assert response.status_code == 404

    def test_categories_list_with_counts(self, api_client, setup_problem):
        url = reverse('category-list')
        response = api_client.get(url)
        assert response.status_code == 200
        cat_slugs = [c['slug'] for c in response.data]
        assert 'binary-search' in cat_slugs

    def test_student_cannot_access_admin_crud(self, student_client, setup_problem):
        prob, _, _, _, _ = setup_problem
        url = reverse('admin-problem-list-create')
        response = student_client.get(url)
        assert response.status_code == 403

        delete_url = reverse('admin-problem-detail', kwargs={'problem_id': prob.id})
        del_response = student_client.delete(delete_url)
        assert del_response.status_code == 403

    def test_admin_can_view_all_test_cases(self, admin_client, setup_problem):
        prob, _, _, sample_case, hidden_case = setup_problem
        url = reverse('admin-problem-detail', kwargs={'problem_id': prob.id})
        response = admin_client.get(url)
        assert response.status_code == 200

        all_case_ids = [c['id'] for c in response.data['test_cases']]
        assert sample_case.id in all_case_ids
        assert hidden_case.id in all_case_ids

    def test_admin_create_problem(self, admin_client, setup_problem):
        _, cat, tag, _, _ = setup_problem
        url = reverse('admin-problem-list-create')
        payload = {
            "title": "Merge Sorted Lists",
            "description": "Merge two lists into one.",
            "difficulty": "medium",
            "challenge_level": 2,
            "category_id": cat.id,
            "tag_ids": [tag.id],
            "xp_reward": 100,
            "is_published": True
        }
        response = admin_client.post(url, data=payload, format='json')
        assert response.status_code == 201
        assert response.data['title'] == "Merge Sorted Lists"
        assert response.data['slug'] == "merge-sorted-lists"

    def test_admin_create_problem_with_category_slug_and_test_cases(self, admin_client):
        url = reverse('admin-problem-list-create')
        payload = {
            "title": "Two Sum Problem",
            "description": "Find indices of two numbers that add up to target.",
            "difficulty": "easy",
            "challenge_level": 1,
            "category_slug": "algorithms",
            "xp_reward": 50,
            "test_cases": [
                {"input_data": "2 7 11 15\n9", "expected_output": "0 1", "is_sample": True, "order": 1},
                {"input_data": "3 2 4\n6", "expected_output": "1 2", "is_sample": False, "order": 2},
            ],
            "is_published": True
        }
        response = admin_client.post(url, data=payload, format='json')
        assert response.status_code == 201
        assert response.data['title'] == "Two Sum Problem"
        created_prob = Problem.objects.get(id=response.data['id'])
        assert created_prob.category.slug == "algorithms"
        assert created_prob.test_cases.count() == 2
        sample_tc = created_prob.test_cases.filter(is_sample=True).first()
        assert sample_tc is not None
        assert sample_tc.expected_output == "0 1"

    def test_problem_slug_collision_resolution(self, setup_problem):
        _, category, *_ = setup_problem
        p1 = Problem.objects.create(
            title="Duplicate Title",
            description="First problem",
            difficulty="easy",
            category=category,
        )
        assert p1.slug == "duplicate-title"

        p2 = Problem.objects.create(
            title="Duplicate Title",
            description="Second problem with identical title",
            difficulty="easy",
            category=category,
        )
        assert p2.slug == "duplicate-title-1"

        p3 = Problem.objects.create(
            title="Duplicate Title",
            description="Third problem with identical title",
            difficulty="easy",
            category=category,
        )
        assert p3.slug == "duplicate-title-2"

    def test_admin_update_problem_invalid_category_fails_cleanly(self, admin_client, setup_problem):
        sample_problem, *_ = setup_problem
        url = reverse('admin-problem-detail', kwargs={'problem_id': sample_problem.id})
        response = admin_client.patch(url, data={"category_id": 999999}, format='json')
        assert response.status_code == 400
        assert "category_id" in response.data or "detail" in response.data

    def test_list_orders_by_display_order_within_tier(self, api_client, db):
        category = Category.objects.create(name="Python Track", slug="python", display_order=1)
        for order in (3, 1, 2):
            Problem.objects.create(
                title=f"Problem {order}",
                slug=f"problem-{order}",
                description="Test ordering.",
                difficulty="easy",
                challenge_level=1,
                display_order=order,
                category=category,
                is_published=True,
            )

        url = reverse('problem-list')
        response = api_client.get(url)
        assert response.status_code == 200
        slugs = [p['slug'] for p in response.data['results']]
        assert slugs == ['problem-1', 'problem-2', 'problem-3']


@pytest.mark.django_db
class TestChaptersAndOrdering:
    def test_chapter_model_and_problem_default_ordering(self):
        ch2 = Chapter.objects.create(
            slug="b02-variables",
            title="Variables",
            stage=Chapter.STAGE_BEGINNER,
            order=2,
            summary="Learn variables.",
            challenge_level=1,
        )
        ch1 = Chapter.objects.create(
            title="First Output",
            stage=Chapter.STAGE_BEGINNER,
            order=1,
            summary="Print output.",
            challenge_level=1,
        )
        assert ch1.slug == "first-output"
        assert list(Chapter.objects.all()) == [ch1, ch2]

        cat = Category.objects.create(name="Python Track", slug="python")
        p3 = Problem.objects.create(
            title="Third",
            slug="py-third",
            base_slug="third",
            description="Third",
            difficulty="easy",
            challenge_level=1,
            display_order=3,
            chapter=ch2,
            category=cat,
            language="python",
            is_published=True,
        )
        p1 = Problem.objects.create(
            title="First",
            slug="py-first",
            base_slug="first",
            description="First",
            difficulty="easy",
            challenge_level=1,
            display_order=1,
            chapter=ch1,
            category=cat,
            language="python",
            is_published=True,
        )
        p2 = Problem.objects.create(
            title="Second",
            slug="py-second",
            base_slug="second",
            description="Second",
            difficulty="easy",
            challenge_level=1,
            display_order=2,
            chapter=ch1,
            category=cat,
            language="python",
            is_published=True,
        )
        assert list(Problem.objects.all()) == [p1, p2, p3]

    def test_selector_ordering_with_and_without_filters(self):
        cat = Category.objects.create(name="Python Track", slug="python")
        for order, slug in [(3, "py-c"), (1, "py-a"), (2, "py-b")]:
            Problem.objects.create(
                title=f"Prob {order}",
                slug=slug,
                base_slug=slug.removeprefix("py-"),
                description="Desc",
                difficulty="easy",
                challenge_level=1,
                display_order=order,
                category=cat,
                language="python",
                is_published=True,
            )

        assert [p.display_order for p in problem_list()] == [1, 2, 3]
        assert [p.display_order for p in problem_list(filters={"category": "python"})] == [1, 2, 3]
        assert [p.display_order for p in problem_list(filters={"ordering": "challenge_level"})] == [1, 2, 3]

    def test_list_and_detail_serializers_include_chapter_display_order_and_base_slug(self, api_client):
        chapter = Chapter.objects.create(
            slug="b01-first-output",
            title="First Output",
            stage=Chapter.STAGE_BEGINNER,
            order=1,
            summary="First output.",
            challenge_level=1,
        )
        cat = Category.objects.create(name="Python Track", slug="python")
        prob = Problem.objects.create(
            title="Hello, World!",
            slug="py-hello-world",
            base_slug="hello-world",
            description="Print Hello, World!",
            difficulty="easy",
            challenge_level=1,
            display_order=1,
            chapter=chapter,
            category=cat,
            language="python",
            is_published=True,
        )
        TestCase.objects.create(
            problem=prob,
            input_data="",
            expected_output="Hello, World!",
            is_sample=True,
            order=1,
        )

        list_res = api_client.get(reverse('problem-list'))
        assert list_res.status_code == 200
        item = next(p for p in list_res.data['results'] if p['slug'] == 'py-hello-world')
        assert item['display_order'] == 1
        assert item['base_slug'] == 'hello-world'
        assert item['chapter'] == {
            'slug': 'b01-first-output',
            'title': 'First Output',
            'stage': 'beginner',
            'order': 1,
        }

        detail_res = api_client.get(reverse('problem-detail', kwargs={'slug': prob.slug}))
        assert detail_res.status_code == 200
        assert detail_res.data['display_order'] == 1
        assert detail_res.data['base_slug'] == 'hello-world'
        assert detail_res.data['chapter'] == item['chapter']
        assert detail_res.data['sample_test_cases'][0]['input_data'] == ''

    def test_admin_create_and_update_accepts_chapter_display_order_base_slug_and_empty_input(self, admin_client):
        chapter = Chapter.objects.create(
            slug="b01-first-output",
            title="First Output",
            stage=Chapter.STAGE_BEGINNER,
            order=1,
            summary="First output.",
            challenge_level=1,
        )
        cat = Category.objects.create(name="Python Track", slug="python")

        create_res = admin_client.post(
            reverse('admin-problem-list-create'),
            data={
                "title": "Hello, World!",
                "slug": "py-hello-world",
                "base_slug": "hello-world",
                "display_order": 1,
                "chapter": chapter.id,
                "description": "Print Hello, World!",
                "difficulty": "easy",
                "challenge_level": 1,
                "category": cat.id,
                "language": "python",
                "is_published": True,
                "test_cases": [
                    {
                        "input_data": "",
                        "expected_output": "Hello, World!",
                        "is_sample": True,
                        "order": 1,
                    }
                ],
            },
            format='json',
        )
        assert create_res.status_code == 201
        assert create_res.data['display_order'] == 1
        assert create_res.data['base_slug'] == 'hello-world'
        assert create_res.data['chapter'] == chapter.id

        prob_id = create_res.data['id']
        tc_res = admin_client.post(
            f"/api/v1/admin/problems/{prob_id}/test-cases/",
            data={"input_data": "", "expected_output": "Hello, World!", "is_sample": False, "order": 2},
            format='json',
        )
        assert tc_res.status_code == 201
        assert tc_res.data['input_data'] == ""

    def test_empty_input_runs_through_dev_engine_and_judge0_payload(self):
        engine = DevFallbackEngine()
        result = engine.execute(
            source_code='print("Hello, World!")\n',
            language='python',
            stdin='',
            expected_output='Hello, World!',
        )
        assert result.status == SubmissionStatus.ACCEPTED

        j0_payload = Judge0Engine()._build_payload(
            source_code='print("Hello, World!")\n',
            lang_id=71,
            stdin='',
            expected_output='Hello, World!',
            time_limit=2.0,
            memory_limit=262144,
        )
        assert j0_payload['stdin'] == ''

    def test_empty_input_submission_evaluation_pipeline(self):
        user = user_register(
            username="emptyinputstudent",
            email="emptyinput@test.local",
            password="StudentPassword123!",
            display_name="Empty Input Student",
            is_active=True,
        )
        cat = Category.objects.create(name="Python Track", slug="python")
        prob = Problem.objects.create(
            title="Hello, World!",
            slug="py-hello-world-eval",
            base_slug="hello-world-eval",
            description="Print Hello, World!",
            difficulty="easy",
            challenge_level=1,
            display_order=1,
            category=cat,
            language="python",
            is_published=True,
        )
        TestCase.objects.create(
            problem=prob,
            input_data="",
            expected_output="Hello, World!",
            is_sample=True,
            order=1,
        )
        submission = Submission.objects.create(
            user=user,
            problem=prob,
            language="python",
            source_code='print("Hello, World!")\n',
            status=SubmissionStatus.PENDING,
        )
        evaluate_submission_task(submission.id)
        submission.refresh_from_db()
        assert submission.status == SubmissionStatus.ACCEPTED
        assert submission.passed_test_cases_count == 1

    def test_migration_backfill_base_slug_strips_track_prefixes(self):
        cat = Category.objects.create(name="Python Track", slug="python")
        py_p = Problem.objects.create(
            title="Py",
            slug="py-sample-sum",
            description="d",
            difficulty="easy",
            category=cat,
        )
        js_p = Problem.objects.create(
            title="Js",
            slug="js-sample-sum",
            description="d",
            difficulty="easy",
            category=cat,
        )
        cpp_p = Problem.objects.create(
            title="Cpp",
            slug="cpp-sample-sum",
            description="d",
            difficulty="easy",
            category=cat,
        )
        mig = importlib.import_module('apps.problems.migrations.0003_chapters_and_ordering')
        mig.backfill_base_slug(django_apps, None)

        py_p.refresh_from_db()
        js_p.refresh_from_db()
        cpp_p.refresh_from_db()
        assert py_p.base_slug == "sample-sum"
        assert js_p.base_slug == "sample-sum"
        assert cpp_p.base_slug == "sample-sum"


@pytest.mark.django_db
class TestChaptersAndNavigationAPI:
    def test_chapters_endpoint_anonymous_and_authenticated(self, api_client):
        py_cat = Category.objects.create(name="Python Track", slug="python", display_order=1)
        js_cat = Category.objects.create(name="JavaScript Track", slug="javascript", display_order=2)

        ch2 = Chapter.objects.create(
            slug="ch-02", title="Chapter Two", stage="beginner", order=2, summary="Second chapter."
        )
        ch1 = Chapter.objects.create(
            slug="ch-01", title="Chapter One", stage="beginner", order=1, summary="First chapter."
        )

        p1 = Problem.objects.create(
            title="P1", slug="py-p1", base_slug="p1", description="d",
            difficulty="easy", challenge_level=1, display_order=1,
            category=py_cat, chapter=ch1, language="python", is_published=True,
        )
        p2 = Problem.objects.create(
            title="P2", slug="py-p2", base_slug="p2", description="d",
            difficulty="easy", challenge_level=1, display_order=2,
            category=py_cat, chapter=ch1, language="python", is_published=True,
        )
        Problem.objects.create(
            title="P3 Draft", slug="py-p3", base_slug="p3", description="d",
            difficulty="easy", challenge_level=1, display_order=3,
            category=py_cat, chapter=ch1, language="python", is_published=False,
        )
        Problem.objects.create(
            title="JS P1", slug="js-p1", base_slug="p1", description="d",
            difficulty="easy", challenge_level=1, display_order=1,
            category=js_cat, chapter=ch1, language="javascript", is_published=True,
        )
        p4 = Problem.objects.create(
            title="P4", slug="py-p4", base_slug="p4", description="d",
            difficulty="easy", challenge_level=1, display_order=10,
            category=py_cat, chapter=ch2, language="python", is_published=True,
        )

        url = reverse('chapter-list')
        # Anonymous request
        anon_res = api_client.get(url, {'track': 'python'})
        assert anon_res.status_code == 200
        assert [c['slug'] for c in anon_res.data] == ['ch-01', 'ch-02']
        assert anon_res.data[0]['total'] == 2
        assert anon_res.data[0]['first_problem_slug'] == 'py-p1'
        assert anon_res.data[0]['solved'] is None
        assert anon_res.data[0]['first_unsolved_problem_slug'] is None
        assert anon_res.data[1]['total'] == 1
        assert anon_res.data[1]['summary'] == 'Second chapter.'

        # Authenticated user solves p1 (ch1) and p4 (ch2)
        learner = user_register(
            username="roadmap_user",
            email="roadmap@test.local",
            password="Password123!",
            display_name="Roadmap",
            is_active=True,
        )
        UserProgress.objects.create(user=learner, problem=p1, solved=True, xp_awarded=20)
        UserProgress.objects.create(user=learner, problem=p4, solved=True, xp_awarded=20)
        # An unsolved progress record should not count as solved
        UserProgress.objects.create(user=learner, problem=p2, solved=False, xp_awarded=0)

        access_token, _ = user_generate_tokens(user=learner)
        api_client.cookies['access_token'] = access_token
        auth_res = api_client.get(url, {'track': 'python'})
        assert auth_res.status_code == 200
        assert auth_res.data[0]['solved'] == 1
        assert auth_res.data[0]['first_unsolved_problem_slug'] == 'py-p2'
        assert auth_res.data[1]['solved'] == 1
        assert auth_res.data[1]['first_unsolved_problem_slug'] is None

        # Unknown track returns 404
        missing_res = api_client.get(url, {'track': 'rust'})
        assert missing_res.status_code == 404

    def test_problem_detail_prev_next_and_siblings(self, api_client):
        py_cat = Category.objects.create(name="Python Track", slug="python", display_order=1)
        js_cat = Category.objects.create(name="JavaScript Track", slug="javascript", display_order=2)
        cpp_cat = Category.objects.create(name="C++ Track", slug="cpp", display_order=3)
        ch = Chapter.objects.create(slug="ch-nav", title="Nav", stage="beginner", order=1)

        Problem.objects.create(
            title="First", slug="py-first", base_slug="first", description="d",
            difficulty="easy", challenge_level=1, display_order=1,
            category=py_cat, chapter=ch, language="python", is_published=True,
        )
        Problem.objects.create(
            title="Second", slug="py-second", base_slug="second", description="d",
            difficulty="easy", challenge_level=1, display_order=2,
            category=py_cat, chapter=ch, language="python", is_published=True,
        )
        Problem.objects.create(
            title="Third", slug="py-third", base_slug="third", description="d",
            difficulty="easy", challenge_level=1, display_order=3,
            category=py_cat, chapter=ch, language="python", is_published=True,
        )
        Problem.objects.create(
            title="JS Second", slug="js-second", base_slug="second", description="d",
            difficulty="easy", challenge_level=1, display_order=2,
            category=js_cat, chapter=ch, language="javascript", is_published=True,
        )
        Problem.objects.create(
            title="Cpp Second Draft", slug="cpp-second", base_slug="second", description="d",
            difficulty="easy", challenge_level=1, display_order=2,
            category=cpp_cat, chapter=ch, language="cpp", is_published=False,
        )

        res_mid = api_client.get(reverse('problem-detail', kwargs={'slug': 'py-second'}))
        assert res_mid.status_code == 200
        assert res_mid.data['prev_problem_slug'] == 'py-first'
        assert res_mid.data['next_problem_slug'] == 'py-third'
        assert len(res_mid.data['siblings']) == 1
        assert res_mid.data['siblings'][0]['slug'] == 'js-second'
        assert res_mid.data['siblings'][0]['language'] == 'javascript'

        res_first = api_client.get(reverse('problem-detail', kwargs={'slug': 'py-first'}))
        assert res_first.status_code == 200
        assert res_first.data['prev_problem_slug'] is None
        assert res_first.data['next_problem_slug'] == 'py-second'
        assert res_first.data['siblings'] == []


