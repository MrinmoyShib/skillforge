"""Tests for chapter videos: YouTube URL parser, CSV import, selector, API, and reporting."""
import csv
from io import StringIO
from pathlib import Path

import pytest
from django.core.management import call_command
from django.urls import reverse
from rest_framework.test import APIClient

from apps.accounts.services.auth_services import user_generate_tokens, user_register
from apps.problems.models import Category, Chapter, ChapterVideo, Problem
from apps.problems.selectors.problem_selectors import help_videos_for_problem
from apps.problems.serializers.output import ChapterVideoOutputSerializer
from apps.problems.utils.youtube import parse_youtube_url

CSV_TEMPLATE = Path(__file__).resolve().parents[3] / 'data' / 'chapter_videos.csv'


class TestYouTubeUrlParser:
    def test_parses_youtu_be_and_watch_urls_with_timestamps(self):
        assert parse_youtube_url('https://youtu.be/dQw4w9WgXcQ?t=90') == ('dQw4w9WgXcQ', 90)
        assert parse_youtube_url('https://www.youtube.com/watch?v=kLZgQWjnUz0&t=1m30s') == (
            'kLZgQWjnUz0',
            90,
        )
        assert parse_youtube_url('https://m.youtube.com/watch?v=abc_DEF-123&t=1h2m3s') == (
            'abc_DEF-123',
            3723,
        )
        assert parse_youtube_url('https://youtube.com/watch?v=abcDEF12345') == ('abcDEF12345', 0)

    @pytest.mark.parametrize(
        'bad_url',
        [
            'https://vimeo.com/123456789',
            'https://evil.example.com/watch?v=dQw4w9WgXcQ',
            'https://www.youtube.com/watch?v=short',
            'not-a-url',
        ],
    )
    def test_rejects_non_youtube_or_invalid_ids(self, bad_url):
        with pytest.raises(ValueError):
            parse_youtube_url(bad_url)


@pytest.mark.django_db
class TestImportChapterVideosCommand:
    def test_import_dry_run_upsert_and_bad_rows(self, tmp_path):
        ch = Chapter.objects.create(
            slug='b01-first-output',
            title='First Output',
            stage='beginner',
            order=1,
        )
        csv_file = tmp_path / 'videos.csv'
        rows = [
            {
                'chapter_slug': 'b01-first-output',
                'language': 'python',
                'youtube_url': 'https://www.youtube.com/watch?v=kLZgQWjnUz0&t=1m30s',
                'start_seconds': '',
                'end_seconds': '300',
                'channel_name': 'freeCodeCamp',
                'video_title': 'Python Print Tutorial',
            },
            {
                'chapter_slug': 'b01-first-output',
                'language': '',
                'youtube_url': '',
                'start_seconds': '',
                'end_seconds': '',
                'channel_name': '',
                'video_title': 'Skipped Row',
            },
            {
                'chapter_slug': 'b01-first-output',
                'language': 'python',
                'youtube_url': 'https://vimeo.com/123456',
                'start_seconds': '',
                'end_seconds': '',
                'channel_name': 'Bad',
                'video_title': 'Bad Domain',
            },
            {
                'chapter_slug': 'missing-chapter',
                'language': 'python',
                'youtube_url': 'https://youtu.be/dQw4w9WgXcQ',
                'start_seconds': '10',
                'end_seconds': '',
                'channel_name': 'Bad',
                'video_title': 'Missing Chapter',
            },
        ]
        fields = list(rows[0].keys())
        with csv_file.open('w', encoding='utf-8', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)

        # Dry run writes nothing
        dry_out = StringIO()
        call_command(
            'import_chapter_videos',
            str(csv_file),
            '--dry-run',
            stdout=dry_out,
            stderr=StringIO(),
        )
        assert ChapterVideo.objects.count() == 0
        assert 'created=1, updated=0, skipped=1, errors=2' in dry_out.getvalue()

        # Real run creates 1 valid row and skips/errors the rest
        out = StringIO()
        call_command('import_chapter_videos', str(csv_file), stdout=out, stderr=StringIO())
        assert 'created=1, updated=0, skipped=1, errors=2' in out.getvalue()
        assert ChapterVideo.objects.count() == 1
        vid = ChapterVideo.objects.get(chapter=ch, language='python', youtube_id='kLZgQWjnUz0')
        assert vid.start_seconds == 90
        assert vid.end_seconds == 300
        assert vid.channel_name == 'freeCodeCamp'
        assert vid.watch_url == 'https://www.youtube.com/watch?v=kLZgQWjnUz0&t=90s'

        # Update start_seconds via CSV override and re-import (upsert)
        rows[0]['start_seconds'] = '120'
        rows[0]['video_title'] = 'Updated Title'
        with csv_file.open('w', encoding='utf-8', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        out2 = StringIO()
        call_command('import_chapter_videos', str(csv_file), stdout=out2, stderr=StringIO())
        assert 'created=0, updated=1, skipped=1, errors=2' in out2.getvalue()
        vid.refresh_from_db()
        assert vid.start_seconds == 120
        assert vid.title == 'Updated Title'


def test_committed_chapter_videos_csv_data():
    assert CSV_TEMPLATE.exists()
    with CSV_TEMPLATE.open('r', encoding='utf-8', newline='') as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == 58
    for row in rows:
        youtube_id, _ = parse_youtube_url(row['youtube_url'])
        assert len(youtube_id) == 11
        assert row['channel_name'].strip()
        assert row['video_title'].strip()
    lang_specific = [r for r in rows if r['language'] in ('python', 'javascript', 'cpp')]
    lang_neutral = [r for r in rows if r['language'] == '']
    assert len(lang_specific) == 42
    assert len(lang_neutral) == 16


@pytest.mark.django_db
class TestChapterVideoSelectorSerializerAndAPI:
    def test_selector_orders_language_specific_first_and_excludes_inactive(self):
        py_cat = Category.objects.create(name='Python Track', slug='python', display_order=1)
        ch = Chapter.objects.create(slug='i01-searching', title='Searching', stage='intermediate', order=11)
        prob = Problem.objects.create(
            title='Linear Search',
            slug='py-linear-search',
            base_slug='linear-search',
            description='d',
            difficulty='medium',
            challenge_level=3,
            display_order=51,
            category=py_cat,
            chapter=ch,
            language='python',
            is_published=True,
        )

        ChapterVideo.objects.create(
            chapter=ch,
            language='',
            youtube_id='neutral1111',
            title='Neutral Search Lesson',
            channel_name='Algo Channel',
            start_seconds=45,
            order=1,
            is_active=True,
        )
        ChapterVideo.objects.create(
            chapter=ch,
            language='python',
            youtube_id='python11111',
            title='Python Search Lesson',
            channel_name='Py Channel',
            start_seconds=272,
            order=5,
            is_active=True,
        )
        ChapterVideo.objects.create(
            chapter=ch,
            language='cpp',
            youtube_id='cpp11111111',
            title='C++ Only Lesson',
            channel_name='CPP Channel',
            order=1,
            is_active=True,
        )
        ChapterVideo.objects.create(
            chapter=ch,
            language='python',
            youtube_id='inactive111',
            title='Inactive Lesson',
            channel_name='Py Channel',
            order=0,
            is_active=False,
        )

        selected = help_videos_for_problem(prob)
        assert [v.youtube_id for v in selected] == ['python11111', 'neutral1111']

        serialized = ChapterVideoOutputSerializer(selected, many=True).data
        assert serialized[0]['title'] == 'Python Search Lesson'
        assert serialized[0]['watch_url'] == 'https://www.youtube.com/watch?v=python11111&t=272s'
        assert serialized[0]['language'] == 'python'

        # Problem detail endpoint includes help_videos
        client = APIClient()
        res = client.get(reverse('problem-detail', kwargs={'slug': 'py-linear-search'}))
        assert res.status_code == 200
        assert [v['title'] for v in res.data['help_videos']] == [
            'Python Search Lesson',
            'Neutral Search Lesson',
        ]

    def test_report_broken_video_requires_auth_and_increments_count(self):
        ch = Chapter.objects.create(slug='b02-vars', title='Vars', stage='beginner', order=2)
        video = ChapterVideo.objects.create(
            chapter=ch,
            language='python',
            youtube_id='vid12345678',
            title='Variables',
            channel_name='Tutor',
        )
        url = reverse('chapter-video-report', kwargs={'video_id': video.id})
        client = APIClient()

        unauth_res = client.post(url)
        assert unauth_res.status_code in (401, 403)

        student = user_register(
            username='vidreporter',
            email='vidreporter@test.local',
            password='Password123!',
            display_name='Reporter',
            is_active=True,
        )
        token, _ = user_generate_tokens(user=student)
        client.cookies['access_token'] = token

        res = client.post(url)
        assert res.status_code == 200
        assert res.data['report_count'] == 1
        video.refresh_from_db()
        assert video.report_count == 1
