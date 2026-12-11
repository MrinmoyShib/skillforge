"""Tests for the seed_challenges management command and curriculum JSON integrity."""
import json
from io import StringIO
from pathlib import Path

import pytest
from django.core.management import call_command
from django.core.management.base import CommandError

from apps.accounts.models import User, UserProfile
from apps.achievements.models import Achievement, UserAchievement
from apps.problems.models import Category, Chapter, Problem, Tag, TestCase
from apps.progress.models import ActivityLog, UserProgress
from apps.submissions.models import Submission, SubmissionResult, SubmissionStatus

DATA_DIR = Path(__file__).resolve().parents[1] / 'data'
CHAPTERS_JSON = DATA_DIR / 'chapters.json'
CHALLENGES_DIR = DATA_DIR / 'challenges'


def _make_challenge(**overrides):
    base = {
        'base_slug': 'hello-world',
        'title': 'Hello, World!',
        'chapter': 'b01-first-output',
        'stage': 'beginner',
        'display_order': 1,
        'difficulty': 'easy',
        'challenge_level': 1,
        'xp_reward': 10,
        'tag_slugs': ['basics', 'first-output'],
        'description': 'Print Hello, World!',
        'input_format': 'There is no input.',
        'output_format': 'One line: Hello, World!',
        'constraints': 'None.',
        'examples': [{'input': '', 'output': 'Hello, World!', 'explanation': 'Direct print.'}],
        'starters': {
            'python': 'print("Hello, World!")\n',
            'javascript': 'console.log("Hello, World!");\n',
            'cpp': '#include <iostream>\nint main() { return 0; }\n',
        },
        'test_cases': [
            {'order': 1, 'input': '', 'output': 'Hello, World!', 'is_sample': True},
            {'order': 2, 'input': '', 'output': 'Hello, World!', 'is_sample': False},
            {'order': 3, 'input': '', 'output': 'Hello, World!', 'is_sample': False},
            {'order': 4, 'input': '', 'output': 'Hello, World!', 'is_sample': False},
        ],
    }
    base.update(overrides)
    return base


def _write_batch(tmp_path: Path, filename: str, items: list[dict]) -> Path:
    batch_dir = tmp_path / 'challenges'
    batch_dir.mkdir(parents=True, exist_ok=True)
    (batch_dir / filename).write_text(json.dumps(items), encoding='utf-8')
    return batch_dir


@pytest.mark.django_db
class TestSeedChallengesCommand:
    def test_creates_rows_handles_empty_input_and_is_idempotent(self, tmp_path):
        c1 = _make_challenge(
            time_limits={'python': 4.0, 'javascript': 3.5, 'cpp': 2.5},
        )
        c2 = _make_challenge(
            base_slug='add-two',
            title='Add Two',
            chapter='b02-variables-and-input',
            display_order=8,
            tag_slugs=['math'],
            test_cases=[
                {'order': 1, 'input': '2 3', 'output': '5', 'is_sample': True},
                {'order': 2, 'input': '0 0', 'output': '0', 'is_sample': False},
                {'order': 3, 'input': '-1 4', 'output': '3', 'is_sample': False},
                {'order': 4, 'input': '10 20', 'output': '30', 'is_sample': False},
            ],
        )
        batch_dir = _write_batch(tmp_path, 'batch01.json', [c1, c2])

        out = StringIO()
        call_command('seed_challenges', path=str(batch_dir), stdout=out)

        assert Chapter.objects.count() == 30
        assert Category.objects.count() == 3
        assert Problem.objects.count() == 6
        assert Tag.objects.filter(slug='first-output', name='First Output').exists()

        py_hello = Problem.objects.get(slug='py-hello-world')
        assert py_hello.base_slug == 'hello-world'
        assert py_hello.display_order == 1
        assert py_hello.chapter.slug == 'b01-first-output'
        assert py_hello.time_limit_seconds == 4.0
        assert py_hello.test_cases.count() == 4
        assert py_hello.test_cases.get(order=1).input_data == ''

        cpp_hello = Problem.objects.get(slug='cpp-hello-world')
        assert cpp_hello.time_limit_seconds == 2.5

        # Update test cases (remove order 4) and re-run to verify idempotency and stale-order cleanup
        c1['test_cases'] = c1['test_cases'][:3]
        _write_batch(tmp_path, 'batch01.json', [c1, c2])
        call_command('seed_challenges', path=str(batch_dir), stdout=StringIO())

        assert Problem.objects.count() == 6
        py_hello_again = Problem.objects.get(slug='py-hello-world')
        assert py_hello_again.id == py_hello.id
        assert list(py_hello_again.test_cases.values_list('order', flat=True)) == [1, 2, 3]

    def test_replace_deletes_old_problems_and_cascades(self, tmp_path):
        old_cat = Category.objects.create(name='Python Track', slug='python', display_order=1)
        old_prob = Problem.objects.create(
            title='Old Challenge',
            slug='py-old-challenge',
            description='Old',
            difficulty='easy',
            category=old_cat,
            language='python',
            is_published=True,
        )
        old_tc = TestCase.objects.create(problem=old_prob, input_data='1', expected_output='1', order=1)
        user = User.objects.create_user(username='oldsolver', email='old@test.local', password='Password123!')
        sub = Submission.objects.create(
            user=user,
            problem=old_prob,
            language='python',
            source_code='print(1)',
            status=SubmissionStatus.ACCEPTED,
        )
        SubmissionResult.objects.create(
            submission=sub,
            test_case=old_tc,
            status=SubmissionStatus.ACCEPTED,
            order=1,
        )

        batch_dir = _write_batch(tmp_path, 'batch01.json', [_make_challenge()])
        out = StringIO()
        call_command('seed_challenges', path=str(batch_dir), replace=True, yes=True, stdout=out)

        assert not Problem.objects.filter(slug='py-old-challenge').exists()
        assert Submission.objects.count() == 0
        assert SubmissionResult.objects.count() == 0
        assert Problem.objects.count() == 3
        assert '1 problem(s), 1 submission(s), and 1 submission result(s)' in out.getvalue()

    def test_reset_progress_clears_gamification_state(self, tmp_path):
        user = User.objects.create_user(username='proguser', email='prog@test.local', password='Password123!')
        profile = UserProfile.objects.create(
            user=user,
            total_xp=500,
            current_level=3,
            problems_solved_count=10,
            current_streak_days=5,
        )
        cat = Category.objects.create(name='Python Track', slug='python', display_order=1)
        prob = Problem.objects.create(
            title='Legacy',
            slug='py-legacy',
            description='Legacy',
            difficulty='easy',
            category=cat,
            language='python',
            is_published=True,
        )
        UserProgress.objects.create(user=user, problem=prob, solved=True, xp_awarded=50)
        ActivityLog.objects.create(user=user, description='Solved Legacy')
        ach = Achievement.objects.create(
            name='First',
            slug='first',
            description='First',
            criteria_type=Achievement.CriteriaType.FIRST_SOLVE,
            criteria_value=1,
        )
        UserAchievement.objects.create(user=user, achievement=ach)

        batch_dir = _write_batch(tmp_path, 'batch01.json', [_make_challenge()])
        call_command(
            'seed_challenges',
            path=str(batch_dir),
            replace=True,
            reset_progress=True,
            yes=True,
            stdout=StringIO(),
        )

        profile.refresh_from_db()
        assert profile.total_xp == 0
        assert profile.current_level == 1
        assert profile.problems_solved_count == 0
        assert profile.current_streak_days == 0
        assert profile.last_solve_date is None
        assert UserProgress.objects.count() == 0
        assert ActivityLog.objects.count() == 0
        assert UserAchievement.objects.count() == 0

    def test_dry_run_leaves_database_unchanged(self, tmp_path):
        old_cat = Category.objects.create(name='Python Track', slug='python', display_order=1)
        Problem.objects.create(
            title='Existing',
            slug='py-existing',
            description='Existing',
            difficulty='easy',
            category=old_cat,
            language='python',
        )
        batch_dir = _write_batch(tmp_path, 'batch01.json', [_make_challenge()])

        out = StringIO()
        call_command('seed_challenges', path=str(batch_dir), replace=True, dry_run=True, stdout=out)

        assert Chapter.objects.count() == 0
        assert Problem.objects.count() == 1
        assert Problem.objects.filter(slug='py-existing').exists()
        assert '[DRY RUN]' in out.getvalue()

    @pytest.mark.parametrize(
        'items,expected_err',
        [
            (
                [_make_challenge(starters={'python': 'print(1)', 'javascript': 'console.log(1);'})],
                'missing starter code',
            ),
            (
                [
                    _make_challenge(base_slug='dup', display_order=1),
                    _make_challenge(base_slug='dup', display_order=2),
                ],
                'Duplicate base_slug',
            ),
            (
                [
                    _make_challenge(base_slug='one', display_order=1),
                    _make_challenge(base_slug='two', display_order=1),
                ],
                'Duplicate display_order',
            ),
            (
                [_make_challenge(chapter='unknown-chapter')],
                'unknown chapter',
            ),
            (
                [_make_challenge(test_cases=[{'order': 1, 'input': '', 'output': '1', 'is_sample': False}])],
                'sample test case',
            ),
        ],
    )
    def test_validation_errors_abort_without_writing(self, tmp_path, items, expected_err):
        batch_dir = _write_batch(tmp_path, 'batch01.json', items)
        with pytest.raises(CommandError, match=expected_err):
            call_command('seed_challenges', path=str(batch_dir), stdout=StringIO())

        assert Chapter.objects.count() == 0
        assert Problem.objects.count() == 0


def test_committed_curriculum_json_integrity():
    chapters = json.loads(CHAPTERS_JSON.read_text(encoding='utf-8'))
    assert len(chapters) == 30
    assert [c['order'] for c in chapters] == list(range(1, 31))
    chapters_by_slug = {c['slug']: c for c in chapters}
    assert len(chapters_by_slug) == 30

    if not CHALLENGES_DIR.exists():
        return

    json_files = sorted(CHALLENGES_DIR.glob('*.json'))
    seen_slugs = set()
    seen_orders = set()
    stage_counts = {'beginner': 0, 'intermediate': 0, 'expert': 0}
    chapter_counts = {slug: 0 for slug in chapters_by_slug}

    for json_file in json_files:
        challenges = json.loads(json_file.read_text(encoding='utf-8'))
        for ch in challenges:
            base_slug = ch['base_slug']
            assert base_slug not in seen_slugs
            seen_slugs.add(base_slug)

            order = ch['display_order']
            assert order not in seen_orders
            seen_orders.add(order)

            chapter = chapters_by_slug[ch['chapter']]
            assert ch['xp_reward'] == chapter['xp_reward']
            stage_counts[ch['stage']] += 1
            chapter_counts[ch['chapter']] += 1

            starters = ch['starters']
            for lang in ('python', 'javascript', 'cpp'):
                assert isinstance(starters.get(lang), str) and starters[lang].strip()

            tcs = ch['test_cases']
            assert any(tc['is_sample'] for tc in tcs)
            min_tests = 2 if ch['challenge_level'] == 1 else 4
            assert len(tcs) >= min_tests
            for tc in tcs:
                assert len(tc['input'].encode('utf-8')) <= 250 * 1024

    assert len(seen_slugs) == 150
    assert seen_orders == set(range(1, 151))
    assert stage_counts == {'beginner': 50, 'intermediate': 50, 'expert': 50}
    assert all(count == 5 for count in chapter_counts.values())


@pytest.mark.django_db
def test_seed_challenges_loads_complete_450_problem_curriculum():
    call_command('seed_challenges', stdout=StringIO())
    assert Chapter.objects.count() == 30
    assert Category.objects.count() == 3
    assert Problem.objects.count() == 450
    assert Problem.objects.filter(category__slug='python').count() == 150
    assert Problem.objects.filter(category__slug='javascript').count() == 150
    assert Problem.objects.filter(category__slug='cpp').count() == 150

