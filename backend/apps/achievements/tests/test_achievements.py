import pytest
from django.core.management import call_command
from rest_framework.test import APIClient

from apps.accounts.models import User, UserProfile
from apps.achievements.models import Achievement, UserAchievement
from apps.achievements.services.achievement_engine import check_and_grant_achievements
from apps.problems.models import Category, Chapter, Problem
from apps.progress.services.progress_services import record_problem_solved


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def student_user(db):
    user = User.objects.create_user(
        username="ach_student",
        email="ach_student@example.com",
        password="TestPassword123!"
    )
    UserProfile.objects.create(user=user, display_name="Achievement Student")
    return user


@pytest.fixture
def seed_achievements_fixture(db):
    first_blood, _ = Achievement.objects.get_or_create(
        slug="first-blood",
        defaults={
            "name": "First Blood",
            "description": "Solve first problem",
            "icon": "⚔️",
            "criteria_type": Achievement.CriteriaType.FIRST_SOLVE,
            "criteria_value": 1,
            "xp_bonus": 25
        }
    )
    solver, _ = Achievement.objects.get_or_create(
        slug="problem-solver",
        defaults={
            "name": "Problem Solver",
            "description": "Solve 5 problems",
            "icon": "💡",
            "criteria_type": Achievement.CriteriaType.PROBLEMS_COUNT,
            "criteria_value": 5,
            "xp_bonus": 50
        }
    )
    return {"first_blood": first_blood, "solver": solver}


@pytest.fixture
def sample_problem(db):
    category, _ = Category.objects.get_or_create(name="Logic", slug="logic")
    return Problem.objects.create(
        title="Ach Test Problem",
        slug="ach-test-problem",
        description="Testing achievements",
        difficulty="easy",
        category=category,
        challenge_level=1,
        is_published=True
    )


@pytest.mark.django_db
class TestAchievementsAPI:
    def test_list_achievements_unauthenticated(self, api_client, seed_achievements_fixture):
        res = api_client.get("/api/v1/achievements/")
        assert res.status_code == 200
        data = res.json()
        assert len(data) >= 2
        assert all(item["is_unlocked"] is False for item in data)

    def test_first_blood_granted_on_first_solve(self, student_user, sample_problem, seed_achievements_fixture):
        # Initial: no achievements
        assert UserAchievement.objects.filter(user=student_user).count() == 0

        # Solve problem
        record_problem_solved(user=student_user, problem=sample_problem, submission=None)

        # Check First Blood granted
        grants = list(UserAchievement.objects.filter(user=student_user))
        assert len(grants) == 1
        assert grants[0].achievement.slug == "first-blood"

        # Check bonus XP applied (50 base + 25 bonus = 75)
        student_user.profile.refresh_from_db()
        assert student_user.profile.total_xp == 75

    def test_anti_duplicate_achievement_grant(self, student_user, seed_achievements_fixture):
        student_user.profile.problems_solved_count = 1
        student_user.profile.save()

        granted_first = check_and_grant_achievements(student_user)
        assert len(granted_first) == 1
        assert granted_first[0].slug == "first-blood"

        # Second check: already earned, must return empty
        granted_second = check_and_grant_achievements(student_user)
        assert len(granted_second) == 0
        assert UserAchievement.objects.filter(user=student_user).count() == 1

    def test_achievement_bonus_xp_recalculates_level_and_logs_level_up(self, student_user, seed_achievements_fixture):
        from apps.progress.models import ActivityLog
        # User starts at 135 XP (Level 1, threshold for Level 2 is 150)
        student_user.profile.total_xp = 135
        student_user.profile.current_level = 1
        student_user.profile.problems_solved_count = 1
        student_user.profile.save()

        # Grant first-blood (awards 25 XP bonus -> total 160 XP -> crosses into Level 2)
        granted = check_and_grant_achievements(student_user)
        assert len(granted) == 1
        assert granted[0].slug == "first-blood"

        student_user.profile.refresh_from_db()
        assert student_user.profile.total_xp == 160
        assert student_user.profile.current_level == 2

        # Verify ActivityLog has LEVEL_UP
        level_up_log = ActivityLog.objects.filter(
            user=student_user,
            activity_type=ActivityLog.ActivityType.LEVEL_UP
        ).first()
        assert level_up_log is not None
        assert "Level 2" in level_up_log.description

    def test_seed_achievements_thresholds_and_modest_xp_bonuses(self, db):
        Category.objects.get_or_create(slug="python", defaults={"name": "Python Track", "display_order": 1})
        Category.objects.get_or_create(slug="javascript", defaults={"name": "JavaScript Track", "display_order": 2})
        Category.objects.get_or_create(slug="cpp", defaults={"name": "C++ Track", "display_order": 3})

        call_command("seed_achievements")

        chapter_ach = Achievement.objects.get(slug="chapter-complete")
        assert chapter_ach.name == "Chapter Complete"
        assert chapter_ach.criteria_type == Achievement.CriteriaType.CHAPTER_COMPLETE
        assert chapter_ach.criteria_value == 5

        track_ach = Achievement.objects.get(slug="track-master")
        assert track_ach.name == "Track Master"
        assert track_ach.criteria_type == Achievement.CriteriaType.TRACK_COMPLETE
        assert track_ach.criteria_value == 150

        # Ensure no single achievement bonus can skip a level (smallest gap is 150 XP)
        for ach in Achievement.objects.all():
            assert ach.xp_bonus < 150

    def test_chapter_complete_and_track_master_unlock(self, student_user):
        py_cat, _ = Category.objects.get_or_create(slug="python", defaults={"name": "Python Track", "display_order": 1})
        ch = Chapter.objects.create(
            slug="b01-first-output",
            title="First Output",
            stage=Chapter.STAGE_BEGINNER,
            order=1,
            summary="First output.",
            challenge_level=1,
        )
        Achievement.objects.create(
            name="Chapter Complete",
            slug="chapter-complete",
            description="Finish a chapter.",
            criteria_type=Achievement.CriteriaType.CHAPTER_COMPLETE,
            criteria_value=5,
            xp_bonus=25,
        )
        Achievement.objects.create(
            name="Track Master",
            slug="track-master",
            description="Finish a track.",
            criteria_type=Achievement.CriteriaType.TRACK_COMPLETE,
            criteria_value=5,
            xp_bonus=50,
        )

        probs = [
            Problem.objects.create(
                title=f"P{i}",
                slug=f"py-p{i}",
                base_slug=f"p{i}",
                description="desc",
                difficulty="easy",
                challenge_level=1,
                display_order=i,
                chapter=ch,
                category=py_cat,
                language="python",
                xp_reward=10,
                is_published=True,
            )
            for i in range(1, 6)
        ]

        for prob in probs[:4]:
            record_problem_solved(user=student_user, problem=prob, submission=None)
        assert not UserAchievement.objects.filter(user=student_user, achievement__slug="chapter-complete").exists()
        assert not UserAchievement.objects.filter(user=student_user, achievement__slug="track-master").exists()

        record_problem_solved(user=student_user, problem=probs[4], submission=None)
        assert UserAchievement.objects.filter(user=student_user, achievement__slug="chapter-complete").exists()
        assert UserAchievement.objects.filter(user=student_user, achievement__slug="track-master").exists()

