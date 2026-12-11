"""
Selectors (database queries) for problems, categories, tags, and test cases.
"""
from typing import Any, Dict, Optional

from django.db.models import Count, Q, QuerySet

from ..models import Category, Chapter, ChapterVideo, Problem, Tag, TestCase


def problem_list(*, filters: Optional[Dict[str, Any]] = None, is_admin: bool = False) -> QuerySet[Problem]:
    """
    Returns filtered and sorted problems with related category and tags.
    Non-admins only see published problems.
    """
    qs = Problem.objects.select_related('category', 'chapter').prefetch_related('tags')

    if not is_admin:
        qs = qs.filter(is_published=True)

    if not filters:
        return qs.order_by('display_order', 'id')

    if 'difficulty' in filters and filters['difficulty']:
        qs = qs.filter(difficulty=filters['difficulty'])

    if 'category' in filters and filters['category']:
        qs = qs.filter(category__slug=filters['category'])

    if 'level' in filters and filters['level']:
        qs = qs.filter(challenge_level=filters['level'])

    if 'search' in filters and filters['search']:
        term = filters['search'].strip()
        qs = qs.filter(Q(title__icontains=term) | Q(description__icontains=term))

    ordering = filters.get('ordering') or 'display_order'
    if ordering == 'display_order':
        return qs.order_by('display_order', 'id')
    return qs.order_by(ordering, 'display_order', 'id')


def problem_get_by_slug(*, slug: str, is_admin: bool = False) -> Optional[Problem]:
    """
    Returns a single problem by slug with sample test cases, prev/next slugs, and language siblings.
    """
    qs = Problem.objects.select_related('category', 'chapter').prefetch_related('tags')
    if not is_admin:
        qs = qs.filter(is_published=True)

    problem = qs.filter(slug=slug).first()
    if not problem:
        return None

    # Preload only sample test cases for public presentation
    problem.sample_test_cases = list(
        TestCase.objects.filter(problem=problem, is_sample=True).order_by('order', 'id')
    )

    # Previous and next problem slugs within the same track in curriculum order
    track_qs = Problem.objects.filter(category_id=problem.category_id)
    if not is_admin:
        track_qs = track_qs.filter(is_published=True)
    ordered_problems = list(track_qs.order_by('display_order', 'id').values_list('id', 'slug'))

    prev_slug = None
    next_slug = None
    for idx, (pid, _) in enumerate(ordered_problems):
        if pid == problem.id:
            if idx > 0:
                prev_slug = ordered_problems[idx - 1][1]
            if idx + 1 < len(ordered_problems):
                next_slug = ordered_problems[idx + 1][1]
            break

    problem.prev_problem_slug = prev_slug
    problem.next_problem_slug = next_slug

    # Sibling versions of the same challenge in other language tracks
    if problem.base_slug:
        sibling_qs = Problem.objects.select_related('category').filter(
            base_slug=problem.base_slug
        ).exclude(id=problem.id)
        if not is_admin:
            sibling_qs = sibling_qs.filter(is_published=True)
        problem.siblings = [
            {
                'slug': sibling.slug,
                'language': sibling.language,
                'track_slug': sibling.category.slug if sibling.category else '',
                'track_name': sibling.category.name if sibling.category else '',
            }
            for sibling in sibling_qs.order_by('category__display_order', 'language')
        ]
    else:
        problem.siblings = []

    problem.help_videos = help_videos_for_problem(problem)

    return problem


def help_videos_for_problem(problem: Problem) -> list[ChapterVideo]:
    """
    Returns active tutorial videos for the problem's chapter matching its language
    or language-neutral, ordered language-specific first.
    """
    if not problem.chapter_id:
        return []

    videos = list(
        ChapterVideo.objects.filter(
            chapter_id=problem.chapter_id,
            is_active=True,
        ).filter(Q(language=problem.language) | Q(language=ChapterVideo.LANGUAGE_ALL))
    )
    videos.sort(key=lambda v: (0 if v.language == problem.language else 1, v.order, v.id))
    return videos


def problem_get_by_id(*, problem_id: int) -> Optional[Problem]:
    """
    Returns a single problem by ID with full test cases (for admin & internal evaluation).
    """
    problem = Problem.objects.select_related('category', 'chapter').prefetch_related('tags').filter(id=problem_id).first()
    if problem:
        problem.test_cases_list = list(
            TestCase.objects.filter(problem=problem).order_by('order', 'id')
        )
    return problem


def category_list() -> QuerySet[Category]:
    """
    Returns categories annotated with the count of published problems.
    """
    return Category.objects.annotate(
        problem_count=Count('problems', filter=Q(problems__is_published=True))
    ).order_by('display_order', 'name')


def chapter_list_for_track(*, track_slug: str, user=None) -> Optional[list[dict]]:
    """
    Returns chapters in curriculum order with total counts for a track, plus
    solved counts and first unsolved problem slug for authenticated users.
    Returns None if the track category does not exist.
    """
    if not Category.objects.filter(slug=track_slug).exists():
        return None

    from apps.progress.models import UserProgress

    chapters = list(Chapter.objects.all().order_by('order', 'slug'))
    track_problems = (
        Problem.objects.filter(
            is_published=True,
            category__slug=track_slug,
            chapter__isnull=False,
        )
        .order_by('display_order', 'id')
        .values_list('chapter_id', 'id', 'slug')
    )

    problems_by_chapter: Dict[int, list[tuple[int, str]]] = {}
    for chapter_id, problem_id, problem_slug in track_problems:
        problems_by_chapter.setdefault(chapter_id, []).append((problem_id, problem_slug))

    is_authenticated = bool(user and user.is_authenticated)
    solved_problem_ids: set[int] = set()
    if is_authenticated:
        solved_problem_ids = set(
            UserProgress.objects.filter(
                user=user,
                solved=True,
                problem__category__slug=track_slug,
                problem__is_published=True,
            ).values_list('problem_id', flat=True)
        )

    results = []
    for chapter in chapters:
        chapter_problems = problems_by_chapter.get(chapter.id, [])
        first_problem_slug = chapter_problems[0][1] if chapter_problems else None

        if is_authenticated:
            solved_count = sum(1 for pid, _ in chapter_problems if pid in solved_problem_ids)
            first_unsolved = next(
                (pslug for pid, pslug in chapter_problems if pid not in solved_problem_ids),
                None,
            )
        else:
            solved_count = None
            first_unsolved = None

        results.append({
            'slug': chapter.slug,
            'title': chapter.title,
            'stage': chapter.stage,
            'order': chapter.order,
            'summary': chapter.summary,
            'total': len(chapter_problems),
            'first_problem_slug': first_problem_slug,
            'solved': solved_count,
            'first_unsolved_problem_slug': first_unsolved,
        })

    return results


def tag_list() -> QuerySet[Tag]:
    return Tag.objects.all().order_by('name')


def test_cases_for_problem(*, problem_id: int, only_samples: bool = False) -> QuerySet[TestCase]:
    """
    Returns test cases for a problem.
    """
    qs = TestCase.objects.filter(problem_id=problem_id).order_by('order', 'id')
    if only_samples:
        qs = qs.filter(is_sample=True)
    return qs

