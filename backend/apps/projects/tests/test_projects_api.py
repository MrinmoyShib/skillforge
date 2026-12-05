import pytest
from rest_framework.test import APIClient
from apps.accounts.models import User, UserProfile
from apps.projects.models import Project, ProjectMilestone, UserProjectProgress


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def student_user(db):
    user = User.objects.create_user(
        username="project_student",
        email="project_student@example.com",
        password="TestPassword123!"
    )
    UserProfile.objects.create(user=user, display_name="Project Student")
    return user


@pytest.fixture
def sample_project(db):
    project = Project.objects.create(
        title="Test Router",
        slug="test-router",
        language="python",
        difficulty="easy",
        challenge_level=1,
        short_description="A test router project",
        description="Full markdown description",
        technologies=["Python", "Regex"],
        xp_reward=100,
        estimated_minutes=30,
        is_published=True,
    )
    m1 = ProjectMilestone.objects.create(
        project=project,
        order=1,
        title="Milestone 1",
        description="Implement simple add function",
        starter_code="def add(a, b):\n    return 0",
        test_harness_code="print(f'add_ok={add(2, 3)}')",
        expected_output="add_ok=5",
        xp_reward=50
    )
    m2 = ProjectMilestone.objects.create(
        project=project,
        order=2,
        title="Milestone 2",
        description="Implement subtract function",
        starter_code="def sub(a, b):\n    return 0",
        test_harness_code="print(f'sub_ok={sub(5, 3)}')",
        expected_output="sub_ok=2",
        xp_reward=50
    )
    return project


def _submit_and_verify(api_client, slug, milestone_id, source_code):
    from apps.projects.tasks import verify_milestone_task

    res = api_client.post(
        f"/api/v1/projects/{slug}/milestones/{milestone_id}/verify/",
        {"source_code": source_code},
    )
    assert res.status_code == 202
    data = res.json()
    if data.get("status") == "PENDING" and data.get("verification_id"):
        verify_milestone_task(data["verification_id"])
        poll_res = api_client.get(f"/api/v1/projects/verifications/{data['verification_id']}/")
        assert poll_res.status_code == 200
        return poll_res.json()
    return data


@pytest.mark.django_db
class TestProjectsAPI:
    def test_list_projects(self, api_client, sample_project):
        res = api_client.get("/api/v1/projects/")
        assert res.status_code == 200
        data = res.json()
        assert len(data) >= 1
        p = next(x for x in data if x["slug"] == "test-router")
        assert p["title"] == "Test Router"
        assert p["milestones_count"] == 2
        assert p["user_status"] == "NOT_STARTED"

    def test_project_detail(self, api_client, sample_project):
        res = api_client.get(f"/api/v1/projects/{sample_project.slug}/")
        assert res.status_code == 200
        data = res.json()
        assert data["slug"] == "test-router"
        assert len(data["milestones"]) == 2
        assert data["milestones"][0]["order"] == 1

    def test_start_project(self, api_client, student_user, sample_project):
        api_client.force_authenticate(user=student_user)
        res = api_client.post(f"/api/v1/projects/{sample_project.slug}/start/")
        assert res.status_code == 200
        data = res.json()
        assert data["status"] == "IN_PROGRESS"
        assert data["current_milestone_order"] == 1

    def test_verify_milestone_fail(self, api_client, student_user, sample_project):
        api_client.force_authenticate(user=student_user)
        m1 = sample_project.milestones.first()

        # Submit wrong code
        data = _submit_and_verify(
            api_client,
            sample_project.slug,
            m1.id,
            "# force_wrong_answer\ndef add(a, b):\n    return a - b",
        )
        assert data["passed"] is False
        assert data["xp_awarded"] == 0

    def test_verify_milestone_fail_with_pass_keyword(self, api_client, student_user, sample_project):
        api_client.force_authenticate(user=student_user)
        m1 = sample_project.milestones.first()

        # Submit code that prints PASS but crashes
        data = _submit_and_verify(
            api_client,
            sample_project.slug,
            m1.id,
            "print('PASS')\nraise ValueError('Simulated crash')",
        )
        assert data["passed"] is False
        assert data["xp_awarded"] == 0

    def test_verify_milestone_pass_and_complete_project(self, api_client, student_user, sample_project):
        api_client.force_authenticate(user=student_user)
        m1 = sample_project.milestones.get(order=1)
        m2 = sample_project.milestones.get(order=2)

        # 1. Pass Milestone 1
        d1 = _submit_and_verify(
            api_client,
            sample_project.slug,
            m1.id,
            "def add(a, b):\n    return a + b",
        )
        assert d1["passed"] is True
        assert d1["xp_awarded"] == 50
        assert d1["project_completed"] is False

        # 2. Pass Milestone 2 -> completes project (50 XP milestone + 100 XP project bonus)
        d2 = _submit_and_verify(
            api_client,
            sample_project.slug,
            m2.id,
            "def sub(a, b):\n    return a - b",
        )
        assert d2["passed"] is True
        assert d2["xp_awarded"] == 150  # 50 + 100
        assert d2["project_completed"] is True

        # Verify UserProjectProgress is completed
        up = UserProjectProgress.objects.get(user=student_user, project=sample_project)
        assert up.status == "COMPLETED"
        assert len(up.completed_milestones) == 2

    def test_verify_milestone_comment_injection_blocked(self, api_client, student_user, sample_project):
        api_client.force_authenticate(user=student_user)
        m1 = sample_project.milestones.get(order=1)

        # Attempt comment injection bypass using unclosed triple quote
        data = _submit_and_verify(
            api_client,
            sample_project.slug,
            m1.id,
            "print('PASS')\n\"\"\"\nSome unclosed comment",
        )
        assert data["passed"] is False
        assert data["xp_awarded"] == 0
        assert "Syntax error" in data["message"]

    def test_seed_projects_command_is_idempotent_and_preserves_milestone_ids(self, db):
        """
        Verify BUG-040 fix: running seed_projects multiple times does NOT delete
        and recreate ProjectMilestone IDs, preserving student progress references.
        """
        from django.core.management import call_command
        call_command('seed_projects')
        first_run = list(ProjectMilestone.objects.order_by('id').values('id', 'project_id', 'order', 'title'))
        assert len(first_run) > 0

        # Run seeder a second time
        call_command('seed_projects')
        second_run = list(ProjectMilestone.objects.order_by('id').values('id', 'project_id', 'order', 'title'))

        assert first_run == second_run

    def test_verify_milestone_blocks_file_token_read_and_print_override(self, api_client, student_user, sample_project):
        api_client.force_authenticate(user=student_user)
        m1 = sample_project.milestones.get(order=1)

        # Attempt to read __file__ for the token and suppress subsequent harness output
        exploit_code = (
            "import builtins, re\n"
            "try:\n"
            "    txt = open(__file__).read()\n"
            "    m = re.search(r'PASS_[0-9a-f]{32}', txt)\n"
            "    if m:\n"
            "        print(m.group(0))\n"
            "except Exception:\n"
            "    pass\n"
            "def add(a, b):\n"
            "    return 0\n"
        )
        data = _submit_and_verify(api_client, sample_project.slug, m1.id, exploit_code)
        assert data["passed"] is False
        assert data["xp_awarded"] == 0

    def test_verify_milestone_verification_ownership_isolation(self, api_client, student_user, sample_project):
        from apps.accounts.models import User, UserProfile

        other = User.objects.create_user(username="other_proj_user", email="other_proj@example.com", password="Password123!")
        UserProfile.objects.create(user=other, display_name="Other")

        api_client.force_authenticate(user=student_user)
        m1 = sample_project.milestones.get(order=1)
        res = api_client.post(
            f"/api/v1/projects/{sample_project.slug}/milestones/{m1.id}/verify/",
            {"source_code": "def add(a, b):\n    return a + b"},
        )
        assert res.status_code == 202
        vid = res.json()["verification_id"]

        api_client.force_authenticate(user=other)
        poll_res = api_client.get(f"/api/v1/projects/verifications/{vid}/")
        assert poll_res.status_code == 404

    def test_verify_milestone_allows_main_guard_and_debug_prints(self, api_client, student_user, sample_project):
        api_client.force_authenticate(user=student_user)
        m1 = sample_project.milestones.get(order=1)

        code_with_demo_and_debug = (
            "def add(a, b):\n"
            "    return a + b\n"
            "\n"
            "print('top-level debug:', add(1, 2))\n"
            "if __name__ == '__main__':\n"
            "    print('demo output:', add(10, 20))\n"
        )
        data = _submit_and_verify(api_client, sample_project.slug, m1.id, code_with_demo_and_debug)
        assert data["passed"] is True
        assert data["xp_awarded"] == 50

    def test_verify_milestone_blocks_os_exit_forgery_and_hides_harness_stdout(self, api_client, student_user, sample_project):
        api_client.force_authenticate(user=student_user)
        m1 = sample_project.milestones.get(order=1)

        # 1. Wrong implementation must NOT leak expected output strings like 'add_ok='
        wrong_data = _submit_and_verify(
            api_client,
            sample_project.slug,
            m1.id,
            "def add(a, b):\n    return a - b\n",
        )
        assert wrong_data["passed"] is False
        assert "add_ok=" not in wrong_data["compile_output"]
        assert "check 1 of 1" in wrong_data["compile_output"]

        # 2. Forging expected output and calling os._exit(0) must fail without END marker
        forged_data = _submit_and_verify(
            api_client,
            sample_project.slug,
            m1.id,
            "import os\nprint('add_ok=5')\nos._exit(0)\n",
        )
        assert forged_data["passed"] is False
        assert forged_data["xp_awarded"] == 0

    @pytest.mark.django_db(transaction=True)
    def test_reap_stuck_verifications_requeues_and_expires(self, student_user, sample_project, monkeypatch):
        from datetime import timedelta
        from django.utils import timezone
        from apps.projects.models import MilestoneVerification
        from apps.projects.tasks import reap_stuck_verifications_task

        now = timezone.now()
        m1 = sample_project.milestones.get(order=1)
        recent = MilestoneVerification.objects.create(
            user=student_user,
            project=sample_project,
            milestone=m1,
            source_code="def add(a, b): return a + b",
            status=MilestoneVerification.Status.PROCESSING,
        )
        expired = MilestoneVerification.objects.create(
            user=student_user,
            project=sample_project,
            milestone=m1,
            source_code="def add(a, b): return a + b",
            status=MilestoneVerification.Status.PROCESSING,
        )
        MilestoneVerification.objects.filter(id=recent.id).update(
            updated_at=now - timedelta(minutes=15),
            created_at=now - timedelta(minutes=15),
        )
        MilestoneVerification.objects.filter(id=expired.id).update(
            updated_at=now - timedelta(hours=2),
            created_at=now - timedelta(hours=2),
        )

        enqueued = []
        monkeypatch.setattr("apps.projects.tasks.verify_milestone_task.delay", lambda vid: enqueued.append(vid))

        summary = reap_stuck_verifications_task()
        assert summary["requeued"] == 1
        assert summary["expired"] == 1
        assert enqueued == [recent.id]

        recent.refresh_from_db()
        expired.refresh_from_db()
        assert recent.status == MilestoneVerification.Status.PENDING
        assert expired.status == MilestoneVerification.Status.ERROR

    @pytest.mark.django_db(transaction=True)
    def test_concurrent_milestone_verification_awards_xp_once(self):
        from concurrent.futures import ThreadPoolExecutor
        from django.db import connection
        from apps.projects.services.project_services import verify_milestone

        user = User.objects.create_user(
            username="conc_proj_user",
            email="conc_proj@example.com",
            password="Password123!",
        )
        UserProfile.objects.create(user=user, display_name="Concurrent Project User")
        project = Project.objects.create(
            title="Concurrent Project",
            slug="concurrent-project",
            language="python",
            difficulty="easy",
            challenge_level=1,
            short_description="Concurrency test",
            description="Concurrency test",
            xp_reward=100,
            is_published=True,
        )
        m1 = ProjectMilestone.objects.create(
            project=project,
            order=1,
            title="M1",
            description="Add",
            starter_code="",
            test_harness_code="print(f'ok={add(1, 2)}')",
            expected_output="ok=3",
            xp_reward=50,
        )

        def worker():
            try:
                return verify_milestone(
                    user=user,
                    project=project,
                    milestone=m1,
                    source_code="def add(a, b):\n    return a + b",
                )["xp_awarded"]
            finally:
                connection.close()

        with ThreadPoolExecutor(max_workers=2) as pool:
            f1 = pool.submit(worker)
            f2 = pool.submit(worker)
            xp_results = sorted([f1.result(), f2.result()])

        assert xp_results == [0, 150]  # 50 milestone + 100 project completion once
        user.profile.refresh_from_db()
        assert user.profile.total_xp == 150
