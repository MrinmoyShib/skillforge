"""
Management command to import curated chapter help videos from a CSV template.
"""
import csv
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from apps.problems.models import Chapter, ChapterVideo
from apps.problems.utils.youtube import parse_youtube_url

VALID_LANGUAGES = {
    ChapterVideo.LANGUAGE_ALL,
    ChapterVideo.LANGUAGE_PYTHON,
    ChapterVideo.LANGUAGE_JAVASCRIPT,
    ChapterVideo.LANGUAGE_CPP,
}


def _parse_optional_int(raw_value: str, field_name: str):
    cleaned = (raw_value or '').strip()
    if not cleaned:
        return None
    try:
        val = int(cleaned)
    except ValueError as exc:
        raise ValueError(f"Invalid integer for {field_name}: {cleaned!r}") from exc
    if val < 0:
        raise ValueError(f"{field_name} cannot be negative: {val}")
    return val


class Command(BaseCommand):
    help = "Imports curated chapter YouTube tutorial links from a CSV file."

    def add_arguments(self, parser):
        parser.add_argument('csv_path', type=str, help="Path to the chapter videos CSV file.")
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help="Validate and preview changes without committing database writes.",
        )

    def handle(self, *args, **options):
        csv_path = Path(options['csv_path'])
        if not csv_path.exists():
            raise CommandError(f"CSV file not found: {csv_path}")

        dry_run = options['dry_run']
        chapters_by_slug = {c.slug: c for c in Chapter.objects.all()}

        created_count = 0
        updated_count = 0
        skipped_count = 0
        error_count = 0

        with csv_path.open('r', encoding='utf-8-sig', newline='') as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames:
                raise CommandError("CSV file is empty or missing header row.")

            with transaction.atomic():
                for row_num, row in enumerate(reader, start=2):
                    youtube_url = (row.get('youtube_url') or '').strip()
                    if not youtube_url:
                        skipped_count += 1
                        continue

                    chapter_slug = (row.get('chapter_slug') or '').strip()
                    chapter = chapters_by_slug.get(chapter_slug)
                    if not chapter:
                        error_count += 1
                        self.stderr.write(f"Row {row_num}: unknown chapter_slug {chapter_slug!r}")
                        continue

                    language = (row.get('language') or '').strip().lower()
                    if language not in VALID_LANGUAGES:
                        error_count += 1
                        self.stderr.write(f"Row {row_num}: invalid language {language!r}")
                        continue

                    try:
                        youtube_id, url_start_seconds = parse_youtube_url(youtube_url)
                        csv_start = _parse_optional_int(row.get('start_seconds'), 'start_seconds')
                        end_seconds = _parse_optional_int(row.get('end_seconds'), 'end_seconds')
                    except ValueError as exc:
                        error_count += 1
                        self.stderr.write(f"Row {row_num}: {exc}")
                        continue

                    start_seconds = csv_start if csv_start is not None else url_start_seconds
                    title = (row.get('video_title') or row.get('title') or '').strip() or chapter.title
                    channel_name = (row.get('channel_name') or '').strip()

                    _, created = ChapterVideo.objects.update_or_create(
                        chapter=chapter,
                        language=language,
                        youtube_id=youtube_id,
                        defaults={
                            'title': title,
                            'channel_name': channel_name,
                            'start_seconds': start_seconds,
                            'end_seconds': end_seconds,
                            'is_active': True,
                        },
                    )
                    if created:
                        created_count += 1
                    else:
                        updated_count += 1

                if dry_run:
                    transaction.set_rollback(True)

        prefix = "[DRY RUN] " if dry_run else ""
        self.stdout.write(
            f"{prefix}Chapter videos import summary: "
            f"created={created_count}, updated={updated_count}, skipped={skipped_count}, errors={error_count}"
        )
