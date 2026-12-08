"""
Management command to seed chapters, language tracks, and challenges from JSON batches.
"""
import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from apps.accounts.models import UserProfile
from apps.achievements.models import UserAchievement
from apps.problems.models import Category, Chapter, Problem, Tag, TestCase
from apps.progress.models import ActivityLog, UserProgress
from apps.submissions.models import Submission, SubmissionResult

DATA_DIR = Path(__file__).resolve().parents[2] / 'data'
DEFAULT_CHAPTERS_FILE = DATA_DIR / 'chapters.json'
DEFAULT_CHALLENGES_DIR = DATA_DIR / 'challenges'

TRACK_DEFINITIONS = [
    {
        'lang': 'python',
        'prefix': 'py',
        'slug': 'python',
        'name': 'Python Track',
        'description': 'Master Python algorithmic problem solving from syntax foundations to dynamic programming.',
        'display_order': 1,
        'time_limit': 3.0,
    },
    {
        'lang': 'javascript',
        'prefix': 'js',
        'slug': 'javascript',
        'name': 'JavaScript Track',
        'description': 'Modern JavaScript & Node.js data structures, array operations, and algorithm design.',
        'display_order': 2,
        'time_limit': 3.0,
    },
    {
        'lang': 'cpp',
        'prefix': 'cpp',
        'slug': 'cpp',
        'name': 'C++ Track',
        'description': 'High-performance systems programming, memory-conscious structures, and competitive algorithms.',
        'display_order': 3,
        'time_limit': 2.0,
    },
]

REQUIRED_CHALLENGE_KEYS = (
    'base_slug',
    'title',
    'chapter',
    'stage',
    'display_order',
    'difficulty',
    'challenge_level',
    'xp_reward',
    'description',
    'starters',
    'test_cases',
)


class Command(BaseCommand):
    help = "Seeds chapters and challenges from JSON batches across Python, JavaScript, and C++ tracks."

    def add_arguments(self, parser):
        parser.add_argument(
            '--replace',
            action='store_true',
            help='Delete existing problems that are not in the loaded challenge set.',
        )
        parser.add_argument(
            '--reset-progress',
            action='store_true',
            help='Reset user XP, level, streaks, activity logs, solve records, and user achievements.',
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Validate and print planned changes, then roll back without writing.',
        )
        parser.add_argument(
            '--path',
            type=str,
            default=None,
            help='Directory containing batch*.json challenge files.',
        )
        parser.add_argument(
            '--yes',
            action='store_true',
            help='Confirm destructive --replace operations without an interactive prompt.',
        )

    def _load_chapters(self, chapters_path: Path) -> list[dict]:
        if not chapters_path.exists():
            raise CommandError(f"Chapters file not found: {chapters_path}")
        try:
            chapters = json.loads(chapters_path.read_text(encoding='utf-8'))
        except json.JSONDecodeError as exc:
            raise CommandError(f"Invalid JSON in {chapters_path}: {exc}") from exc

        if not isinstance(chapters, list) or not chapters:
            raise CommandError(f"{chapters_path} must contain a non-empty list of chapters.")

        seen_slugs = set()
        seen_orders = set()
        for idx, ch in enumerate(chapters):
            slug = ch.get('slug')
            order = ch.get('order')
            if not slug or not ch.get('title') or not ch.get('stage') or order is None:
                raise CommandError(f"Chapter entry #{idx + 1} is missing required fields.")
            if slug in seen_slugs:
                raise CommandError(f"Duplicate chapter slug in chapters.json: {slug}")
            if order in seen_orders:
                raise CommandError(f"Duplicate chapter order in chapters.json: {order}")
            seen_slugs.add(slug)
            seen_orders.add(order)
        return chapters

    def _load_and_validate_challenges(self, challenges_dir: Path, chapter_slugs: set[str]) -> list[dict]:
        if not challenges_dir.exists() or not challenges_dir.is_dir():
            raise CommandError(f"Challenges directory not found: {challenges_dir}")

        json_files = sorted(p for p in challenges_dir.glob('*.json') if p.name != 'chapters.json')
        if not json_files:
            raise CommandError(f"No challenge JSON files found in {challenges_dir}")

        challenges = []
        seen_base_slugs = set()
        seen_display_orders = set()

        for json_file in json_files:
            try:
                items = json.loads(json_file.read_text(encoding='utf-8'))
            except json.JSONDecodeError as exc:
                raise CommandError(f"Invalid JSON in {json_file}: {exc}") from exc

            if not isinstance(items, list):
                raise CommandError(f"{json_file} must contain a JSON array of challenges.")

            for idx, item in enumerate(items, 1):
                if not isinstance(item, dict):
                    raise CommandError(f"{json_file} item #{idx} must be a JSON object.")

                for key in REQUIRED_CHALLENGE_KEYS:
                    if key not in item:
                        raise CommandError(f"{json_file} item #{idx} is missing required field '{key}'.")

                base_slug = item['base_slug']
                if not base_slug or not isinstance(base_slug, str):
                    raise CommandError(f"{json_file} item #{idx} has invalid base_slug.")
                if base_slug in seen_base_slugs:
                    raise CommandError(f"Duplicate base_slug '{base_slug}' across loaded JSON.")
                seen_base_slugs.add(base_slug)

                chapter_slug = item['chapter']
                if chapter_slug not in chapter_slugs:
                    raise CommandError(f"{base_slug}: unknown chapter '{chapter_slug}'.")

                display_order = item['display_order']
                if not isinstance(display_order, int) or display_order <= 0:
                    raise CommandError(f"{base_slug}: display_order must be a positive integer.")
                if display_order in seen_display_orders:
                    raise CommandError(f"Duplicate display_order {display_order} on '{base_slug}'.")
                seen_display_orders.add(display_order)

                starters = item['starters']
                if not isinstance(starters, dict):
                    raise CommandError(f"{base_slug}: starters must be an object.")
                for lang in ('python', 'javascript', 'cpp'):
                    if not isinstance(starters.get(lang), str) or not starters[lang].strip():
                        raise CommandError(f"{base_slug}: missing starter code for '{lang}'.")

                test_cases = item['test_cases']
                if not isinstance(test_cases, list) or not test_cases:
                    raise CommandError(f"{base_slug}: test_cases must be a non-empty list.")
                if not any(tc.get('is_sample') for tc in test_cases):
                    raise CommandError(f"{base_slug}: must include at least one sample test case.")

                seen_tc_orders = set()
                for tc_idx, tc in enumerate(test_cases, 1):
                    for tc_key in ('order', 'input', 'output', 'is_sample'):
                        if tc_key not in tc:
                            raise CommandError(f"{base_slug} test case #{tc_idx} missing '{tc_key}'.")
                    if tc['order'] in seen_tc_orders:
                        raise CommandError(f"{base_slug}: duplicate test case order {tc['order']}.")
                    seen_tc_orders.add(tc['order'])

                challenges.append(item)

        return challenges

    def handle(self, *args, **options):
        challenges_dir = Path(options['path']).resolve() if options['path'] else DEFAULT_CHALLENGES_DIR
        chapters_file = (
            challenges_dir.parent / 'chapters.json'
            if options['path'] and (challenges_dir.parent / 'chapters.json').exists()
            else DEFAULT_CHAPTERS_FILE
        )
        dry_run = bool(options['dry_run'])
        replace = bool(options['replace'])
        reset_progress = bool(options['reset_progress'])
        skip_confirm = bool(options['yes'])

        chapters_data = self._load_chapters(chapters_file)
        chapter_slugs = {ch['slug'] for ch in chapters_data}
        challenges_data = self._load_and_validate_challenges(challenges_dir, chapter_slugs)

        with transaction.atomic():
            chapters_created = 0
            chapters_updated = 0
            chapters_by_slug = {}

            for ch in chapters_data:
                obj, created = Chapter.objects.update_or_create(
                    slug=ch['slug'],
                    defaults={
                        'title': ch['title'],
                        'stage': ch['stage'],
                        'order': ch['order'],
                        'summary': ch.get('summary', ''),
                        'challenge_level': ch.get('challenge_level', 1),
                    },
                )
                chapters_by_slug[obj.slug] = obj
                if created:
                    chapters_created += 1
                else:
                    chapters_updated += 1

            categories_by_lang = {}
            for track in TRACK_DEFINITIONS:
                cat, _ = Category.objects.get_or_create(
                    slug=track['slug'],
                    defaults={
                        'name': track['name'],
                        'description': track['description'],
                        'display_order': track['display_order'],
                    },
                )
                categories_by_lang[track['lang']] = cat

            tags_by_slug = {}
            problems_created = 0
            problems_updated = 0
            test_cases_upserted = 0
            test_cases_deleted = 0
            loaded_problem_slugs = set()

            for ch in challenges_data:
                tag_objs = []
                for tag_slug in ch.get('tag_slugs', []):
                    if tag_slug not in tags_by_slug:
                        tag_obj, _ = Tag.objects.get_or_create(
                            slug=tag_slug,
                            defaults={'name': tag_slug.replace('-', ' ').title()},
                        )
                        tags_by_slug[tag_slug] = tag_obj
                    tag_objs.append(tags_by_slug[tag_slug])

                chapter_obj = chapters_by_slug[ch['chapter']]
                time_limits = ch.get('time_limits') or {}

                for track in TRACK_DEFINITIONS:
                    lang = track['lang']
                    slug = f"{track['prefix']}-{ch['base_slug']}"
                    loaded_problem_slugs.add(slug)

                    problem, created = Problem.objects.update_or_create(
                        slug=slug,
                        defaults={
                            'title': ch['title'],
                            'base_slug': ch['base_slug'],
                            'chapter': chapter_obj,
                            'display_order': ch['display_order'],
                            'difficulty': ch['difficulty'],
                            'challenge_level': ch['challenge_level'],
                            'category': categories_by_lang[lang],
                            'xp_reward': ch['xp_reward'],
                            'description': ch['description'],
                            'input_format': ch.get('input_format', ''),
                            'output_format': ch.get('output_format', ''),
                            'constraints': ch.get('constraints', ''),
                            'examples': ch.get('examples', []),
                            'starter_code': ch['starters'][lang],
                            'language': lang,
                            'time_limit_seconds': float(time_limits.get(lang, track['time_limit'])),
                            'memory_limit_kb': 262144,
                            'is_published': True,
                        },
                    )
                    if created:
                        problems_created += 1
                    else:
                        problems_updated += 1

                    problem.tags.set(tag_objs)

                    active_orders = []
                    for tc in ch['test_cases']:
                        TestCase.objects.update_or_create(
                            problem=problem,
                            order=tc['order'],
                            defaults={
                                'input_data': tc['input'],
                                'expected_output': tc['output'],
                                'is_sample': bool(tc['is_sample']),
                            },
                        )
                        active_orders.append(tc['order'])
                        test_cases_upserted += 1

                    deleted_count, _ = (
                        TestCase.objects.filter(problem=problem)
                        .exclude(order__in=active_orders)
                        .delete()
                    )
                    test_cases_deleted += deleted_count

            replaced_problems = 0
            if replace:
                stale_problems = Problem.objects.exclude(slug__in=loaded_problem_slugs)
                replaced_problems = stale_problems.count()
                stale_submissions = Submission.objects.filter(problem__in=stale_problems).count()
                stale_results = SubmissionResult.objects.filter(submission__problem__in=stale_problems).count()
                self.stdout.write(
                    f"--replace: {replaced_problems} problem(s), "
                    f"{stale_submissions} submission(s), and "
                    f"{stale_results} submission result(s) marked for deletion."
                )
                if replaced_problems > 0 and not dry_run:
                    if not skip_confirm:
                        answer = input("Proceed with deleting these problems and cascading records? [y/N]: ")
                        if answer.strip().lower() not in ('y', 'yes'):
                            raise CommandError("Aborted --replace operation.")
                    stale_problems.delete()

            if reset_progress:
                profiles_reset = UserProfile.objects.update(
                    total_xp=0,
                    current_level=1,
                    problems_solved_count=0,
                    current_streak_days=0,
                    last_solve_date=None,
                )
                progress_deleted, _ = UserProgress.objects.all().delete()
                logs_deleted, _ = ActivityLog.objects.all().delete()
                achievements_deleted, _ = UserAchievement.objects.all().delete()
                self.stdout.write(
                    f"--reset-progress: reset {profiles_reset} profile(s), "
                    f"deleted {progress_deleted} progress record(s), "
                    f"{logs_deleted} activity log(s), and {achievements_deleted} user achievement(s)."
                )

            if dry_run:
                transaction.set_rollback(True)
                self.stdout.write(
                    self.style.WARNING(
                        f"[DRY RUN] Would upsert {chapters_created + chapters_updated} chapters "
                        f"({chapters_created} created, {chapters_updated} updated), "
                        f"{problems_created + problems_updated} problems "
                        f"({problems_created} created, {problems_updated} updated), "
                        f"{test_cases_upserted} test cases ({test_cases_deleted} stale deleted), "
                        f"and delete {replaced_problems} replaced problems. Rolled back."
                    )
                )
                return

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {chapters_created + chapters_updated} chapters "
                f"({chapters_created} created, {chapters_updated} updated), "
                f"{problems_created + problems_updated} problems "
                f"({problems_created} created, {problems_updated} updated), "
                f"{test_cases_upserted} test cases ({test_cases_deleted} stale deleted)"
                + (f", replaced {replaced_problems} old problems." if replace else ".")
            )
        )
