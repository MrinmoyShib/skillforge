"""
Celery asynchronous task for evaluating guided project milestone verifications.
"""
import logging
from datetime import timedelta

from celery import shared_task
from celery.exceptions import MaxRetriesExceededError, Retry
from django.db import transaction
from django.utils import timezone

from .models import MilestoneVerification
from .services.project_services import verify_milestone

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=1, acks_late=True, time_limit=120, soft_time_limit=90)
def verify_milestone_task(self, verification_id: int):
    """
    Executes a queued milestone verification asynchronously inside the sandbox runner.
    """
    with transaction.atomic():
        try:
            verification = (
                MilestoneVerification.objects.select_for_update()
                .select_related('user', 'project', 'milestone')
                .get(id=verification_id)
            )
        except MilestoneVerification.DoesNotExist:
            logger.error(f"MilestoneVerification {verification_id} not found.")
            return

        if verification.status != MilestoneVerification.Status.PENDING:
            logger.info(
                f"Skipping MilestoneVerification {verification_id}: current status is {verification.status}."
            )
            return {
                "verification_id": verification_id,
                "status": verification.status,
                "skipped": True,
            }

        verification.status = MilestoneVerification.Status.PROCESSING
        verification.save(update_fields=['status'])

    try:
        result = verify_milestone(
            user=verification.user,
            project=verification.project,
            milestone=verification.milestone,
            source_code=verification.source_code,
        )
        verification.status = (
            MilestoneVerification.Status.PASSED
            if result['passed']
            else MilestoneVerification.Status.FAILED
        )
        verification.passed = result['passed']
        verification.message = result['message']
        verification.compile_output = result.get('compile_output') or ''
        verification.execution_time = result.get('execution_time')
        verification.xp_awarded = result.get('xp_awarded', 0)
        verification.project_completed = result.get('project_completed', False)
        verification.next_milestone_order = result.get('next_milestone_order')
        verification.save()
        return {
            "verification_id": verification_id,
            "status": verification.status,
            "passed": verification.passed,
        }
    except Exception as exc:
        logger.exception(f"Error verifying milestone {verification_id}: {exc}")
        try:
            if hasattr(self, 'request') and getattr(self.request, 'retries', 0) < self.max_retries:
                verification.status = MilestoneVerification.Status.PENDING
                verification.save(update_fields=['status'])
                raise self.retry(exc=exc, countdown=5)
        except (MaxRetriesExceededError, self.MaxRetriesExceededError):
            pass
        except Retry:
            raise
        except Exception:
            pass

        verification.status = MilestoneVerification.Status.ERROR
        verification.passed = False
        verification.message = "Verification service error."
        verification.compile_output = str(exc)
        verification.save(update_fields=['status', 'passed', 'message', 'compile_output'])
        return {
            "verification_id": verification_id,
            "status": verification.status,
            "error": str(exc),
        }


@shared_task
def reap_stuck_verifications_task(
    stale_minutes: int = 10,
    max_age_hours: int = 1,
    prune_days: int = 30,
):
    """
    Recovers MilestoneVerification jobs stuck in PROCESSING after a worker crash
    and prunes terminal verification logs older than `prune_days`.
    """
    now = timezone.now()
    stale_cutoff = now - timedelta(minutes=stale_minutes)
    expire_cutoff = now - timedelta(hours=max_age_hours)

    stuck_ids = list(
        MilestoneVerification.objects.filter(
            status=MilestoneVerification.Status.PROCESSING,
            updated_at__lt=stale_cutoff,
        ).values_list('id', flat=True)
    )

    requeued_count = 0
    expired_count = 0

    for vid in stuck_ids:
        with transaction.atomic():
            ver = MilestoneVerification.objects.select_for_update().filter(id=vid).first()
            if not ver or ver.status != MilestoneVerification.Status.PROCESSING or ver.updated_at >= stale_cutoff:
                continue
            if ver.created_at < expire_cutoff:
                ver.status = MilestoneVerification.Status.ERROR
                ver.passed = False
                ver.message = "Verification timed out after worker interruption."
                ver.save(update_fields=['status', 'passed', 'message', 'updated_at'])
                expired_count += 1
            else:
                ver.status = MilestoneVerification.Status.PENDING
                ver.save(update_fields=['status', 'updated_at'])
                transaction.on_commit(lambda target_id=ver.id: verify_milestone_task.delay(target_id))
                requeued_count += 1

    prune_cutoff = now - timedelta(days=prune_days)
    pruned_count, _ = MilestoneVerification.objects.filter(
        status__in=[
            MilestoneVerification.Status.PASSED,
            MilestoneVerification.Status.FAILED,
            MilestoneVerification.Status.ERROR,
        ],
        created_at__lt=prune_cutoff,
    ).delete()

    if requeued_count or expired_count or pruned_count:
        logger.info(
            f"MilestoneVerification maintenance: requeued={requeued_count}, "
            f"expired={expired_count}, pruned={pruned_count}"
        )
    return {
        "requeued": requeued_count,
        "expired": expired_count,
        "pruned": pruned_count,
    }

