"""
Celery asynchronous task for executing and grading code submissions.
"""
import logging
from datetime import timedelta

from celery import shared_task
from celery.exceptions import MaxRetriesExceededError, Retry
from django.db import transaction
from django.utils import timezone

from apps.problems.models import TestCase

from .engine import get_execution_engine
from .models import Submission, SubmissionResult, SubmissionStatus

logger = logging.getLogger(__name__)


MAX_OUTPUT_CHARS = 16384


def _truncate_output(text: str, limit: int = MAX_OUTPUT_CHARS) -> str:
    if not text:
        return ""
    if len(text) <= limit:
        return text
    return text[:limit] + "\n...[output truncated]"


def award_xp_and_update_profile(submission):
    """
    Awards XP to user profile only if this is their first Accepted solve on this problem.
    Guarantees anti-farming rule using apps.progress.
    """
    from apps.progress.services.progress_services import record_problem_solved
    return record_problem_solved(
        user=submission.user,
        problem=submission.problem,
        submission=submission
    )


@shared_task(bind=True, max_retries=1, acks_late=True, time_limit=120, soft_time_limit=90)
def evaluate_submission_task(self, submission_id: int):
    """
    Executes a submission against target test cases inside the sandbox runner.
    """
    with transaction.atomic():
        try:
            submission = (
                Submission.objects.select_for_update()
                .select_related('user', 'problem')
                .get(id=submission_id)
            )
        except Submission.DoesNotExist:
            logger.error(f"Submission {submission_id} not found.")
            return

        if submission.status != SubmissionStatus.PENDING:
            logger.info(
                f"Skipping submission {submission_id}: current status is {submission.status}."
            )
            return {
                "submission_id": submission_id,
                "status": submission.status,
                "skipped": True,
            }

        submission.status = SubmissionStatus.PROCESSING
        submission.save(update_fields=['status'])

    try:

        problem = submission.problem
        if submission.is_sample_run:
            test_cases = list(TestCase.objects.filter(problem=problem, is_sample=True).order_by('order', 'id'))
        else:
            test_cases = list(TestCase.objects.filter(problem=problem).order_by('order', 'id'))

        submission.total_test_cases_count = len(test_cases)
        submission.passed_test_cases_count = 0
        submission.save(update_fields=['total_test_cases_count', 'passed_test_cases_count'])

        if not test_cases:
            # Edge case: no test cases defined
            submission.status = SubmissionStatus.INTERNAL_ERROR
            submission.error_message = 'Problem has no test cases configured.'
            submission.save(update_fields=['status', 'error_message'])
            return

        engine = get_execution_engine()

        overall_status = SubmissionStatus.ACCEPTED
        max_exec_time = 0.0
        max_memory = 0
        compile_output = ""
        error_message = ""

        results_list = []

        batch_results = engine.execute_batch(
            source_code=submission.source_code,
            language=submission.language,
            test_cases=[(tc.input_data or "", tc.expected_output or "") for tc in test_cases],
            time_limit=problem.time_limit_seconds,
            memory_limit=problem.memory_limit_kb,
        )

        for tc, res in zip(test_cases, batch_results):
            # Track resource usage
            if res.execution_time and res.execution_time > max_exec_time:
                max_exec_time = res.execution_time
            if res.memory_usage and res.memory_usage > max_memory:
                max_memory = res.memory_usage
            if res.compile_output:
                compile_output = res.compile_output
            if res.error_message:
                error_message = res.error_message

            # Record individual test case result in list
            results_list.append(
                SubmissionResult(
                    submission=submission,
                    test_case=tc,
                    status=res.status,
                    execution_time=res.execution_time,
                    memory_usage=res.memory_usage,
                    actual_output=_truncate_output(res.stdout),
                    stderr_output=_truncate_output(res.stderr),
                    order=tc.order
                )
            )

            if res.status == SubmissionStatus.ACCEPTED:
                submission.passed_test_cases_count += 1
            else:
                # First failure dictates the overall submission status
                if overall_status == SubmissionStatus.ACCEPTED:
                    overall_status = res.status

                # If compilation failed, all other test cases will fail identically — abort loop early
                if res.status == SubmissionStatus.COMPILATION_ERROR:
                    break

        # Atomically replace previous results and update submission status
        with transaction.atomic():
            SubmissionResult.objects.filter(submission=submission).delete()
            SubmissionResult.objects.bulk_create(results_list)
            submission.status = overall_status
            submission.execution_time = round(max_exec_time, 3)
            submission.memory_usage = max_memory
            submission.compile_output = compile_output
            submission.error_message = error_message
            submission.save()

        # If accepted on a full run, award XP
        if overall_status == SubmissionStatus.ACCEPTED and not submission.is_sample_run:
            award_xp_and_update_profile(submission)

        logger.info(f"Submission {submission_id} evaluated with verdict {overall_status} ({submission.passed_test_cases_count}/{submission.total_test_cases_count} passed).")
        return {
            "submission_id": submission_id,
            "status": overall_status,
            "passed": submission.passed_test_cases_count,
            "total": submission.total_test_cases_count
        }
    except Exception as e:
        logger.exception(f"Error evaluating submission {submission_id}: {e}")
        try:
            if hasattr(self, 'request') and getattr(self.request, 'retries', 0) < self.max_retries:
                submission.status = SubmissionStatus.PENDING
                submission.save(update_fields=['status'])
                raise self.retry(exc=e, countdown=5)
        except (MaxRetriesExceededError, self.MaxRetriesExceededError):
            pass
        except Retry:
            raise
        except Exception:
            pass

        submission.status = SubmissionStatus.INTERNAL_ERROR
        submission.error_message = str(e)
        submission.save(update_fields=['status', 'error_message'])
        return {
            "submission_id": submission_id,
            "status": submission.status,
            "error": str(e)
        }


@shared_task
def reap_stuck_submissions_task(stale_minutes: int = 10, max_age_hours: int = 1):
    """
    Periodic reaper task that recovers submissions left in PROCESSING after a worker crash.
    Re-enqueues recent stale submissions and fails expired ones.
    """
    now = timezone.now()
    stale_cutoff = now - timedelta(minutes=stale_minutes)
    expire_cutoff = now - timedelta(hours=max_age_hours)

    stuck_ids = list(
        Submission.objects.filter(
            status=SubmissionStatus.PROCESSING,
            updated_at__lt=stale_cutoff,
        ).values_list('id', flat=True)
    )

    expired_count = 0
    requeued_count = 0

    for sub_id in stuck_ids:
        with transaction.atomic():
            sub = Submission.objects.select_for_update().filter(id=sub_id).first()
            if not sub or sub.status != SubmissionStatus.PROCESSING or sub.updated_at >= stale_cutoff:
                continue
            if sub.created_at < expire_cutoff:
                sub.status = SubmissionStatus.INTERNAL_ERROR
                sub.error_message = "Evaluation timed out after worker interruption."
                sub.save(update_fields=['status', 'error_message', 'updated_at'])
                expired_count += 1
            else:
                sub.status = SubmissionStatus.PENDING
                sub.save(update_fields=['status', 'updated_at'])
                transaction.on_commit(lambda sid=sub.id: evaluate_submission_task.delay(sid))
                requeued_count += 1

    if expired_count or requeued_count:
        logger.warning(
            f"Reaped stuck submissions: requeued={requeued_count}, expired={expired_count}"
        )
    return {"requeued": requeued_count, "expired": expired_count}
