from datetime import timedelta

import pytest
from django.core.management import call_command
from django.utils import timezone
from rest_framework.test import APIClient

from apps.accounts.models import User, UserProfile
from apps.problems.models import Category, Problem
from apps.progress.models import LevelRequirement
from apps.progress.services.leveling import calculate_level
from apps.progress.services.progress_services import record_problem_solved


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def student_user(db):
    user = User.objects.create_user(
        username="progress_student",
        email="student_prog@example.com",
        password="TestPassword123!"
    )
    UserProfile.objects.create(user=user, display_name="Progress Student")
    return user


@pytest.fixture
def sample_problem(db):
    category, _ = Category.objects.get_or_create(name="Algorithms", slug="algorithms")
    return Problem.objects.create(
        title="Test Prog Problem",
        slug="test-prog-problem",
        description="A problem for testing progress",
        difficulty="easy",
        category=category,
        challenge_level=1,
        is_published=True
    )


@pytest.mark.django_db
class TestProgressAPI:
    def test_unauthenticated_progress_fails(self, api_client):
        res = api_client.get("/api/v1/progress/")
        assert res.status_code == 401

    def test_get_user_progress_summary(self, api_client, student_user):
        api_client.force_authenticate(user=student_user)
        res = api_client.get("/api/v1/progress/")
        assert res.status_code == 200
        data = res.json()
        assert data["username"] == "progress_student"
        assert data["current_level"] == 1
        assert data["total_xp"] == 0
        assert data["problems_solved_count"] == 0

    def test_anti_farming_db_constraint(self, student_user, sample_problem):
        # 1. First solve
        xp_first = record_problem_solved(
            user=student_user,
            problem=sample_problem,
            submission=None
        )
        assert xp_first == 50
        student_user.profile.refresh_from_db()
        assert student_user.profile.total_xp == 50
        assert student_user.profile.problems_solved_count == 1

        # 2. Duplicate solve — MUST return 0 and not grant XP
        xp_second = record_problem_solved(
            user=student_user,
            problem=sample_problem,
            submission=None
        )
        assert xp_second == 0
        student_user.profile.refresh_from_db()
        assert student_user.profile.total_xp == 50
        assert student_user.profile.problems_solved_count == 1

    def test_level_calculation_thresholds(self, db):
        call_command("seed_levels")

        boundaries = [
            (0, 1, "Apprentice"),
            (149, 1, "Apprentice"),
            (150, 2, "Junior Coder"),
            (299, 2, "Junior Coder"),
            (300, 3, "Practitioner"),
            (824, 3, "Practitioner"),
            (825, 4, "Specialist"),
            (1749, 4, "Specialist"),
            (1750, 5, "Architect"),
            (3049, 5, "Architect"),
            (3050, 6, "Grandmaster"),
            (5499, 6, "Grandmaster"),
            (5500, 7, "Legend"),
            (8725, 7, "Legend"),
        ]
        for xp, expected_lvl, expected_title in boundaries:
            res = calculate_level(xp)
            assert res["level"] == expected_lvl
            assert res["title"] == expected_title

        mid = calculate_level(225)
        assert mid["current_level_base_xp"] == 150
        assert mid["next_level_xp"] == 300
        assert mid["progress_percent"] == 50.0

        top = calculate_level(8725)
        assert top["next_level_xp"] is None
        assert top["progress_percent"] == 100.0

    def test_default_levels_fallback_boundaries(self, db):
        LevelRequirement.objects.all().delete()
        assert calculate_level(149)["level"] == 1
        assert calculate_level(150)["level"] == 2
        assert calculate_level(299)["level"] == 2
        assert calculate_level(300)["level"] == 3
        assert calculate_level(824)["level"] == 3
        assert calculate_level(825)["level"] == 4
        assert calculate_level(1749)["level"] == 4
        assert calculate_level(1750)["level"] == 5
        assert calculate_level(3049)["level"] == 5
        assert calculate_level(3050)["level"] == 6
        assert calculate_level(5499)["level"] == 6
        assert calculate_level(5500)["level"] == 7

    def test_seed_levels_rebalances_old_thresholds_without_collision(self, db):
        old_levels = [
            (1, 0, "Apprentice"),
            (2, 100, "Junior Coder"),
            (3, 250, "Practitioner"),
            (4, 500, "Specialist"),
            (5, 1000, "Architect"),
            (6, 1750, "Grandmaster"),
            (7, 2750, "Legend"),
        ]
        LevelRequirement.objects.all().delete()
        for lvl, xp, title in old_levels:
            LevelRequirement.objects.create(level=lvl, xp_threshold=xp, title=title)

        call_command("seed_levels")

        rebalanced = list(
            LevelRequirement.objects.order_by("level").values_list("level", "xp_threshold", "title")
        )
        assert rebalanced == [
            (1, 0, "Apprentice"),
            (2, 150, "Junior Coder"),
            (3, 300, "Practitioner"),
            (4, 825, "Specialist"),
            (5, 1750, "Architect"),
            (6, 3050, "Grandmaster"),
            (7, 5500, "Legend"),
        ]

    def test_solved_problems_endpoint(self, api_client, student_user, sample_problem):
        api_client.force_authenticate(user=student_user)

        # Before solve
        res_before = api_client.get("/api/v1/progress/problems/")
        assert res_before.status_code == 200
        assert res_before.json()["solved_problem_ids"] == []

        # Record solve
        record_problem_solved(user=student_user, problem=sample_problem, submission=None)

        # After solve
        res_after = api_client.get("/api/v1/progress/problems/")
        assert res_after.status_code == 200
        data = res_after.json()
        assert data["total_solved"] == 1
        assert sample_problem.id in data["solved_problem_ids"]

    def test_streak_calculation(self, student_user, sample_problem):
        profile = student_user.profile
        profile.last_solve_date = timezone.now().date() - timedelta(days=1)
        profile.current_streak_days = 2
        profile.save()

        record_problem_solved(user=student_user, problem=sample_problem, submission=None)
        profile.refresh_from_db()

        assert profile.current_streak_days == 3
        assert profile.last_solve_date == timezone.now().date()

    def test_level_requirement_cache_invalidation(self, db):
        from django.core.cache import cache

        from apps.progress.services.leveling import get_level_requirements

        # Populate cache
        get_level_requirements()
        assert cache.get('level_requirements') is not None

        # Mutate via save()
        lvl = LevelRequirement.objects.create(level=99, xp_threshold=99999, title="Deity")
        assert cache.get('level_requirements') is None

        # Re-populate cache
        get_level_requirements()
        assert cache.get('level_requirements') is not None

        # Mutate via delete()
        lvl.delete()
        assert cache.get('level_requirements') is None

    @pytest.mark.django_db(transaction=True)
    def test_concurrent_problem_solved_awards_xp_once(self):
        from concurrent.futures import ThreadPoolExecutor

        from django.db import connection

        user = User.objects.create_user(
            username="concurrent_student",
            email="concurrent@example.com",
            password="TestPassword123!",
        )
        UserProfile.objects.create(user=user, display_name="Concurrent Student")
        category, _ = Category.objects.get_or_create(name="Algorithms", slug="algorithms")
        problem = Problem.objects.create(
            title="Concurrent Problem",
            slug="concurrent-problem",
            description="Concurrency test problem",
            difficulty="easy",
            category=category,
            challenge_level=1,
            xp_reward=50,
            is_published=True,
        )

        def worker():
            try:
                return record_problem_solved(user=user, problem=problem, submission=None)
            finally:
                connection.close()

        with ThreadPoolExecutor(max_workers=2) as pool:
            f1 = pool.submit(worker)
            f2 = pool.submit(worker)
            awarded = sorted([f1.result(), f2.result()])

        assert awarded == [0, 50]
        user.profile.refresh_from_db()
        assert user.profile.total_xp == 50
        assert user.profile.problems_solved_count == 1


