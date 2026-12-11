"""
Automated achievement evaluation and granting engine.
"""
import logging

from django.db import transaction
from django.db.models import Count

from apps.problems.models import Problem
from apps.progress.models import ActivityLog, UserProgress
from apps.progress.services.progress_services import award_profile_xp

from ..models import Achievement, UserAchievement

logger = logging.getLogger(__name__)


def check_and_grant_achievements(user) -> list[Achievement]:
    """
    Evaluates all unearned achievements for a user against their latest telemetry
    and grants any newly satisfied badges atomically.
    """
    from apps.accounts.models import UserProfile
    profile = UserProfile.objects.filter(user=user).first()
    if not profile:
        return []

    newly_granted = []

    with transaction.atomic():
        earned_ids = set(
            UserAchievement.objects.filter(user=user).values_list('achievement_id', flat=True)
        )
        unearned_achievements = list(Achievement.objects.exclude(id__in=earned_ids))

        if not unearned_achievements:
            return []

        # Gather user metrics
        solved_count = profile.problems_solved_count
        streak_days = profile.current_streak_days
        current_level = profile.current_level

        # Category totals and user solves map: {category_id: count}
        cat_totals = {
            item['category_id']: item['total']
            for item in Problem.objects.filter(is_published=True)
            .values('category_id')
            .annotate(total=Count('id'))
        }
        cat_counts = (
            UserProgress.objects.filter(user=user, solved=True, problem__is_published=True)
            .values('problem__category_id')
            .annotate(count=Count('id'))
        )
        category_solves_map = {item['problem__category_id']: item['count'] for item in cat_counts}

        # Chapter-in-track totals and user solves map: {(chapter_id, category_id): count}
        chapter_totals = {
            (item['chapter_id'], item['category_id']): item['total']
            for item in Problem.objects.filter(is_published=True, chapter__isnull=False)
            .values('chapter_id', 'category_id')
            .annotate(total=Count('id'))
        }
        chapter_solved = {
            (item['problem__chapter_id'], item['problem__category_id']): item['count']
            for item in UserProgress.objects.filter(
                user=user,
                solved=True,
                problem__is_published=True,
                problem__chapter__isnull=False,
            )
            .values('problem__chapter_id', 'problem__category_id')
            .annotate(count=Count('id'))
        }

        bonus_xp_total = 0

        user_achievements_to_create = []
        activity_logs_to_create = []

        for ach in unearned_achievements:
            eligible = False

            if ach.criteria_type == Achievement.CriteriaType.FIRST_SOLVE:
                eligible = solved_count >= 1
            elif ach.criteria_type == Achievement.CriteriaType.PROBLEMS_COUNT:
                eligible = solved_count >= ach.criteria_value
            elif ach.criteria_type == Achievement.CriteriaType.STREAK_DAYS:
                eligible = streak_days >= ach.criteria_value
            elif ach.criteria_type == Achievement.CriteriaType.LEVEL_REACHED:
                eligible = current_level >= ach.criteria_value
            elif ach.criteria_type == Achievement.CriteriaType.CATEGORY_SOLVE:
                cat_solved = category_solves_map.get(ach.criteria_category_id, 0)
                eligible = cat_solved >= ach.criteria_value
            elif ach.criteria_type == Achievement.CriteriaType.CHAPTER_COMPLETE:
                eligible = any(
                    total >= ach.criteria_value and total > 0 and chapter_solved.get(key, 0) >= total
                    for key, total in chapter_totals.items()
                )
            elif ach.criteria_type == Achievement.CriteriaType.TRACK_COMPLETE:
                eligible = any(
                    total >= ach.criteria_value and total > 0 and category_solves_map.get(cat_id, 0) >= total
                    for cat_id, total in cat_totals.items()
                )

            if eligible:
                user_achievements_to_create.append(UserAchievement(user=user, achievement=ach))
                newly_granted.append(ach)

                if ach.xp_bonus > 0:
                    bonus_xp_total += ach.xp_bonus

                # Log to user activity feed
                activity_logs_to_create.append(
                    ActivityLog(
                        user=user,
                        activity_type=ActivityLog.ActivityType.LEVEL_UP if ach.criteria_type == Achievement.CriteriaType.LEVEL_REACHED else ActivityLog.ActivityType.SOLVE,
                        description=f"Unlocked Achievement: {ach.icon} {ach.name}!",
                        metadata={
                            "achievement_id": ach.id,
                            "achievement_name": ach.name,
                            "achievement_slug": ach.slug,
                            "icon": ach.icon,
                            "xp_bonus": ach.xp_bonus
                        }
                    )
                )
                logger.info(f"Granted achievement '{ach.name}' to user {user.username}.")

        if user_achievements_to_create:
            UserAchievement.objects.bulk_create(user_achievements_to_create)
        if activity_logs_to_create:
            ActivityLog.objects.bulk_create(activity_logs_to_create)

        if bonus_xp_total > 0:
            award_profile_xp(
                user=user,
                xp_amount=bonus_xp_total,
                increment_solved=False,
                update_streak=False,
            )

    return newly_granted
