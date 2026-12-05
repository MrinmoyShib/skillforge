"""
Business logic services for Guided Projects execution and milestone verification.
"""
import logging

from django.db import transaction
from django.utils import timezone

from apps.progress.models import ActivityLog
from apps.progress.services.progress_services import award_profile_xp
from apps.submissions.engine import get_execution_engine
from apps.submissions.models import SubmissionStatus

from ..models import MilestoneVerification, Project, ProjectMilestone, UserProjectProgress

logger = logging.getLogger(__name__)


def start_project(*, user, project: Project) -> UserProjectProgress:
    """
    Initializes user project enrollment if not already started.
    """
    progress, created = UserProjectProgress.objects.get_or_create(
        user=user,
        project=project,
        defaults={
            'status': 'IN_PROGRESS',
            'current_milestone_order': 1,
            'completed_milestones': [],
            'submitted_code': {},
            'started_at': timezone.now(),
        }
    )
    return progress


def _check_milestone_prerequisites(*, user, project: Project, milestone: ProjectMilestone) -> None:
    if milestone.order > 1:
        user_progress = UserProjectProgress.objects.filter(user=user, project=project).first()
        raw_completed = user_progress.completed_milestones if user_progress else []
        completed_ids = set()
        for cid in raw_completed:
            try:
                completed_ids.add(int(cid))
            except (ValueError, TypeError):
                completed_ids.add(cid)
        prior_milestones = project.milestones.filter(order__lt=milestone.order)
        missing_orders = [m.order for m in prior_milestones if m.id not in completed_ids]
        if missing_orders:
            from rest_framework.exceptions import ValidationError
            raise ValidationError(
                {"detail": f"You must complete Milestone {missing_orders[0]} before verifying Milestone {milestone.order}."}
            )


def _validate_student_syntax(*, language: str, source_code: str) -> dict | None:
    if language == 'python':
        import ast
        try:
            ast.parse(source_code)
        except SyntaxError as exc:
            return {
                "passed": False,
                "message": f"Syntax error in your code: {exc.msg} (line {exc.lineno})",
                "compile_output": str(exc),
                "execution_time": 0.0,
                "xp_awarded": 0,
                "project_completed": False,
                "next_milestone_order": None,
            }
    elif language in ('javascript', 'cpp'):
        if source_code.count('/*') > source_code.count('*/'):
            return {
                "passed": False,
                "message": "Syntax error: unclosed multi-line comment /*",
                "compile_output": "Unclosed multi-line comment",
                "execution_time": 0.0,
                "xp_awarded": 0,
                "project_completed": False,
                "next_milestone_order": None,
            }
    return None


def enqueue_milestone_verification(*, user, project: Project, milestone: ProjectMilestone, source_code: str) -> MilestoneVerification:
    """
    Validates prerequisites and syntax, creates a MilestoneVerification record,
    and enqueues asynchronous Celery execution.
    """
    _check_milestone_prerequisites(user=user, project=project, milestone=milestone)

    syntax_err = _validate_student_syntax(language=project.language, source_code=source_code)
    if syntax_err is not None:
        return MilestoneVerification.objects.create(
            user=user,
            project=project,
            milestone=milestone,
            source_code=source_code,
            status=MilestoneVerification.Status.FAILED,
            passed=False,
            message=syntax_err['message'],
            compile_output=syntax_err['compile_output'],
            execution_time=syntax_err['execution_time'],
        )

    from ..tasks import verify_milestone_task

    with transaction.atomic():
        verification = MilestoneVerification.objects.create(
            user=user,
            project=project,
            milestone=milestone,
            source_code=source_code,
            status=MilestoneVerification.Status.PENDING,
            passed=False,
            message="Verification queued in sandbox...",
        )
        transaction.on_commit(lambda vid=verification.id: verify_milestone_task.delay(vid))
        return verification


def verify_milestone(*, user, project: Project, milestone: ProjectMilestone, source_code: str) -> dict:
    """
    Executes student milestone implementation against the milestone verification test harness.
    Uses server-side expected_output comparison when configured, falling back to
    a per-run token for legacy harnesses without expected_output.
    """
    _check_milestone_prerequisites(user=user, project=project, milestone=milestone)

    # 1. Validate student code syntax to prevent multi-line comment injection bypass
    syntax_err = _validate_student_syntax(language=project.language, source_code=source_code)
    if syntax_err is not None:
        return syntax_err

    # 2. Combine student source code with verification test harness
    import secrets
    server_expected = (milestone.expected_output or '').strip()
    use_server_expected = bool(server_expected)

    if use_server_expected:
        harness = milestone.test_harness_code
        expected_stdout = server_expected
    else:
        import uuid
        verification_token = f"PASS_{uuid.uuid4().hex}"
        harness = milestone.test_harness_code.replace('"PASS"', f'"{verification_token}"').replace("'PASS'", f"'{verification_token}'")
        expected_stdout = verification_token

    nonce = secrets.token_hex(16)
    begin_marker = f"__SF_BEGIN_{nonce}__"
    end_marker = f"__SF_END_{nonce}__"

    if project.language == 'python':
        # Unlink __file__ before student code executes, run student code with
        # __name__='student_solution' (so __main__ demo guards don't fire),
        # restore stdout/print, and bracket harness output with non-forgeable markers.
        combined_code = (
            "import builtins as _sf_b, os as _sf_os, sys as _sf_sys\n"
            "try:\n"
            "    if '__file__' in globals() and _sf_os.path.exists(__file__):\n"
            "        _sf_os.unlink(__file__)\n"
            "except OSError:\n"
            "    pass\n"
            "_sf_orig_print = _sf_b.print\n"
            "_sf_orig_stdout = _sf_sys.stdout\n"
            "_sf_ns = {'__name__': 'student_solution', '__builtins__': _sf_b}\n"
            f"exec(compile({source_code!r}, '<student_solution>', 'exec'), _sf_ns)\n"
            "_sf_b.print = _sf_orig_print\n"
            "_sf_sys.stdout = _sf_orig_stdout\n"
            f"_sf_orig_print({begin_marker!r}, flush=True)\n"
            f"exec(compile({harness!r}, '<verification_harness>', 'exec'), _sf_ns)\n"
            f"_sf_orig_print({end_marker!r}, flush=True)\n"
        )
    elif project.language == 'javascript':
        combined_code = (
            f"{source_code}\n\n"
            f"console.log({begin_marker!r});\n"
            f"{harness}\n"
            f"console.log({end_marker!r});\n"
        )
    elif project.language == 'cpp' and 'int main(' in harness:
        rewritten_harness = harness.replace('int main(', 'int _sf_run_tests(', 1)
        combined_code = (
            f"{source_code}\n\n"
            f"{rewritten_harness}\n\n"
            "int main() {\n"
            f"    std::cout << \"{begin_marker}\\n\";\n"
            "    int _sf_rc = _sf_run_tests();\n"
            "    if (_sf_rc != 0) return _sf_rc;\n"
            f"    std::cout << \"{end_marker}\\n\";\n"
            "    return 0;\n"
            "}\n"
        )
    else:
        combined_code = f"{source_code}\n\n// --- AUTOMATED VERIFICATION TEST HARNESS ---\n{harness}"

    # 3. Run in sandboxed execution engine
    engine = get_execution_engine()
    wrapped_expected = f"{begin_marker}\n{expected_stdout}\n{end_marker}"
    result = engine.execute(
        source_code=combined_code,
        language=project.language,
        stdin='',
        expected_output=wrapped_expected,
        time_limit=6.0,
        memory_limit=262144
    )

    # Do not fail solely on WRONG_ANSWER from the engine because the student
    # may have emitted debug prints outside the BEGIN/END harness markers.
    has_error_status = (
        result.status in (
            SubmissionStatus.RUNTIME_ERROR,
            SubmissionStatus.COMPILATION_ERROR,
            SubmissionStatus.TIME_LIMIT_EXCEEDED,
            SubmissionStatus.MEMORY_LIMIT_EXCEEDED,
            SubmissionStatus.INTERNAL_ERROR,
        )
        or bool(result.stderr and 'traceback' in result.stderr.lower())
    )

    raw_lines = [line.strip() for line in (result.stdout or '').splitlines() if line.strip()]
    has_markers = (
        raw_lines.count(begin_marker) == 1
        and raw_lines.count(end_marker) == 1
        and raw_lines[-1] == end_marker
        and raw_lines.index(begin_marker) < len(raw_lines) - 1
    )

    harness_lines = []
    if has_markers:
        start_idx = raw_lines.index(begin_marker) + 1
        harness_lines = raw_lines[start_idx:-1]

    expected_lines = [line.strip() for line in expected_stdout.splitlines() if line.strip()]

    if use_server_expected:
        has_pass_verdict = has_markers and (harness_lines == expected_lines)
    else:
        has_pass_verdict = (
            has_markers
            and bool(harness_lines)
            and harness_lines[-1] == expected_stdout
            and harness_lines.count(expected_stdout) == 1
        )

    passed = (not has_error_status) and has_pass_verdict

    if not passed:
        if result.compile_output or result.stderr or result.error_message:
            diag = result.compile_output or result.stderr or result.error_message
        elif not has_markers:
            diag = "Verification failed: execution exited before completing all verification checks."
        else:
            fail_idx = next(
                (
                    i + 1
                    for i, exp in enumerate(expected_lines)
                    if i >= len(harness_lines) or harness_lines[i] != exp
                ),
                len(expected_lines),
            )
            diag = f"Verification failed on check {fail_idx} of {len(expected_lines)}."

        return {
            "passed": False,
            "message": "Milestone verification failed. Check the diagnostics below.",
            "compile_output": diag,
            "execution_time": result.execution_time,
            "xp_awarded": 0,
            "project_completed": False,
            "next_milestone_order": None,
        }

    # 3. Passed! Update user progress and award XP atomically
    with transaction.atomic():
        progress, _ = UserProjectProgress.objects.select_for_update().get_or_create(
            user=user,
            project=project,
            defaults={
                'status': 'IN_PROGRESS',
                'current_milestone_order': 1,
                'completed_milestones': [],
                'submitted_code': {},
                'started_at': timezone.now(),
            }
        )

        already_completed = milestone.id in progress.completed_milestones
        xp_to_award = 0

        if not already_completed:
            progress.completed_milestones.append(milestone.id)
            xp_to_award += milestone.xp_reward

        # Save submitted code
        submitted_dict = dict(progress.submitted_code or {})
        submitted_dict[str(milestone.id)] = source_code
        progress.submitted_code = submitted_dict

        # Advance milestone order if verifying current milestone
        if milestone.order >= progress.current_milestone_order:
            progress.current_milestone_order = milestone.order + 1

        # Check project completion
        total_milestones = project.milestones.count()
        project_just_completed = False

        if len(progress.completed_milestones) >= total_milestones and progress.status != 'COMPLETED':
            progress.status = 'COMPLETED'
            progress.completed_at = timezone.now()
            xp_to_award += project.xp_reward
            project_just_completed = True

        progress.save()

        # Update user profile XP, level, and streak via shared atomic helper
        if xp_to_award > 0:
            award_profile_xp(
                user=user,
                xp_amount=xp_to_award,
                increment_solved=False,
                update_streak=True,
            )

            # Activity logging
            if project_just_completed:
                ActivityLog.objects.create(
                    user=user,
                    activity_type=ActivityLog.ActivityType.SOLVE,
                    description=f"Completed Guided Project: {project.title} (+{project.xp_reward} XP)",
                    metadata={
                        "project_id": project.id,
                        "project_slug": project.slug,
                        "language": project.language,
                        "xp_awarded": project.xp_reward,
                    }
                )
            elif not already_completed:
                ActivityLog.objects.create(
                    user=user,
                    activity_type=ActivityLog.ActivityType.SOLVE,
                    description=f"Completed Milestone #{milestone.order} for {project.title} (+{milestone.xp_reward} XP)",
                    metadata={
                        "project_id": project.id,
                        "milestone_id": milestone.id,
                        "milestone_order": milestone.order,
                        "xp_awarded": milestone.xp_reward,
                    }
                )

    return {
        "passed": True,
        "message": f"Milestone #{milestone.order} verified successfully!" if not project_just_completed else f"Project Completed! You earned +{xp_to_award} XP!",
        "compile_output": f"All {len(expected_lines)} verification check(s) passed!",
        "execution_time": result.execution_time,
        "xp_awarded": xp_to_award,
        "project_completed": progress.status == 'COMPLETED',
        "next_milestone_order": progress.current_milestone_order if progress.status != 'COMPLETED' else None,
    }
