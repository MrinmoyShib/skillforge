"""
Judge0 isolated code execution engine implementation.
"""
import base64
import logging
import time

import requests
from django.conf import settings

from ..models import SubmissionStatus
from .base import AbstractExecutionEngine, ExecutionResult

logger = logging.getLogger(__name__)

# Judge0 language ID map (CE default)
JUDGE0_LANGUAGE_IDS = {
    'cpp': 54,       # C++ (GCC 9.2.0)
    'c': 50,         # C (GCC 9.2.0)
    'python': 71,    # Python (3.8.1)
    'javascript': 63 # JavaScript (Node.js 12.14.0)
}

# Judge0 status ID mapping to SkillForge SubmissionStatus
JUDGE0_STATUS_MAP = {
    3: SubmissionStatus.ACCEPTED,
    4: SubmissionStatus.WRONG_ANSWER,
    5: SubmissionStatus.TIME_LIMIT_EXCEEDED,
    6: SubmissionStatus.COMPILATION_ERROR,
    7: SubmissionStatus.RUNTIME_ERROR,   # SIGSEGV
    8: SubmissionStatus.RUNTIME_ERROR,   # SIGXFSZ
    9: SubmissionStatus.RUNTIME_ERROR,   # SIGFPE
    10: SubmissionStatus.RUNTIME_ERROR,  # SIGABRT
    11: SubmissionStatus.RUNTIME_ERROR,  # NZEC
    12: SubmissionStatus.RUNTIME_ERROR,  # Other
    13: SubmissionStatus.INTERNAL_ERROR, # Internal Error
    14: SubmissionStatus.INTERNAL_ERROR, # Exec Format Error
}


def _b64_encode(value: str) -> str:
    if not value:
        return ""
    return base64.b64encode(value.encode('utf-8')).decode('utf-8')


def _b64_decode(value: str) -> str:
    if not value:
        return ""
    try:
        return base64.b64decode(value.encode('utf-8')).decode('utf-8', errors='replace')
    except Exception:
        return value


class Judge0Engine(AbstractExecutionEngine):
    """
    Communicates with a self-hosted Judge0 CE server via REST API.
    """
    def __init__(self, base_url: str = None, auth_token: str = None):
        self.base_url = (base_url or getattr(settings, 'JUDGE0_URL', 'http://judge0-server:2358')).rstrip('/')
        self.auth_token = auth_token or getattr(settings, 'JUDGE0_AUTH_TOKEN', '')

    def _get_headers(self) -> dict:
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        if self.auth_token:
            headers['X-Auth-Token'] = self.auth_token
        return headers

    def is_available(self) -> bool:
        """
        Pings Judge0 system info endpoint with Redis caching and circuit breaking.
        Caches health status for 30s; trips circuit breaker after 3 consecutive failures.
        """
        from django.core.cache import cache

        failures = cache.get('judge0_consecutive_failures', 0)
        if failures >= 3:
            return False

        cached_status = cache.get('judge0_available')
        if cached_status is not None:
            return cached_status

        try:
            url = f"{self.base_url}/about"
            resp = requests.get(url, headers=self._get_headers(), timeout=1.5)
            if resp.status_code == 200:
                cache.set('judge0_consecutive_failures', 0, timeout=300)
                cache.set('judge0_available', True, timeout=30)
                return True
            else:
                cache.set('judge0_consecutive_failures', failures + 1, timeout=60)
                cache.set('judge0_available', False, timeout=15)
                return False
        except Exception:
            cache.set('judge0_consecutive_failures', failures + 1, timeout=60)
            cache.set('judge0_available', False, timeout=15)
            return False

    def _build_payload(
        self,
        *,
        source_code: str,
        lang_id: int,
        stdin: str,
        expected_output: str,
        time_limit: float,
        memory_limit: int,
    ) -> dict:
        return {
            "source_code": _b64_encode(source_code),
            "language_id": lang_id,
            "stdin": _b64_encode(stdin or ""),
            "expected_output": _b64_encode((expected_output or "").strip()),
            "cpu_time_limit": time_limit,
            "wall_time_limit": time_limit * 2,
            "memory_limit": memory_limit,
        }

    def _parse_submission_response(self, data: dict) -> ExecutionResult:
        status_id = data.get('status', {}).get('id', 1)
        mapped_status = JUDGE0_STATUS_MAP.get(status_id, SubmissionStatus.INTERNAL_ERROR)
        exec_time = float(data.get('time') or 0.0)
        memory = int(data.get('memory') or 0)
        stdout = _b64_decode(data.get('stdout') or "")
        stderr = _b64_decode(data.get('stderr') or "")
        compile_output = _b64_decode(data.get('compile_output') or "")

        return ExecutionResult(
            status=mapped_status,
            execution_time=exec_time,
            memory_usage=memory,
            stdout=stdout,
            stderr=stderr,
            compile_output=compile_output,
        )

    def execute(
        self,
        *,
        source_code: str,
        language: str,
        stdin: str,
        expected_output: str,
        time_limit: float = 2.0,
        memory_limit: int = 262144
    ) -> ExecutionResult:
        if language not in JUDGE0_LANGUAGE_IDS:
            return ExecutionResult(
                status=SubmissionStatus.INTERNAL_ERROR,
                execution_time=0.0,
                memory_usage=0,
                error_message=f"Unsupported language: {language}"
            )
        lang_id = JUDGE0_LANGUAGE_IDS[language]
        url = f"{self.base_url}/submissions?base64_encoded=true&wait=false"
        payload = self._build_payload(
            source_code=source_code,
            lang_id=lang_id,
            stdin=stdin,
            expected_output=expected_output,
            time_limit=time_limit,
            memory_limit=memory_limit,
        )

        try:
            resp = requests.post(url, json=payload, headers=self._get_headers(), timeout=10.0)
            resp.raise_for_status()
            token = resp.json().get('token')
        except Exception as exc:
            logger.error(f"Failed to submit code to Judge0: {exc}")
            return ExecutionResult(
                status=SubmissionStatus.INTERNAL_ERROR,
                execution_time=0.0,
                memory_usage=0,
                error_message=f"Judge0 connection error: {str(exc)}"
            )

        # Poll for verdict (max 15 attempts, 0.8s interval)
        status_url = f"{self.base_url}/submissions/{token}?base64_encoded=true"
        for _ in range(15):
            time.sleep(0.8)
            try:
                poll_resp = requests.get(status_url, headers=self._get_headers(), timeout=5.0)
                poll_resp.raise_for_status()
                data = poll_resp.json()

                status_id = data.get('status', {}).get('id', 1)
                # 1 = In Queue, 2 = Processing
                if status_id not in (1, 2):
                    return self._parse_submission_response(data)
            except Exception as exc:
                logger.warning(f"Error while polling Judge0 for token {token}: {exc}")

        return ExecutionResult(
            status=SubmissionStatus.INTERNAL_ERROR,
            execution_time=0.0,
            memory_usage=0,
            error_message="Evaluation timed out waiting for Judge0 worker."
        )

    def execute_batch(
        self,
        *,
        source_code: str,
        language: str,
        test_cases: list[tuple[str, str]],
        time_limit: float = 2.0,
        memory_limit: int = 262144,
    ) -> list[ExecutionResult]:
        if not test_cases:
            return []
        if language not in JUDGE0_LANGUAGE_IDS:
            return [
                ExecutionResult(
                    status=SubmissionStatus.INTERNAL_ERROR,
                    execution_time=0.0,
                    memory_usage=0,
                    error_message=f"Unsupported language: {language}",
                )
                for _ in test_cases
            ]

        lang_id = JUDGE0_LANGUAGE_IDS[language]
        batch_url = f"{self.base_url}/submissions/batch?base64_encoded=true"
        payload = {
            "submissions": [
                self._build_payload(
                    source_code=source_code,
                    lang_id=lang_id,
                    stdin=stdin,
                    expected_output=expected_output,
                    time_limit=time_limit,
                    memory_limit=memory_limit,
                )
                for stdin, expected_output in test_cases
            ]
        }

        try:
            resp = requests.post(batch_url, json=payload, headers=self._get_headers(), timeout=15.0)
            resp.raise_for_status()
            token_items = resp.json()
            tokens = [item.get('token') for item in token_items if isinstance(item, dict) and item.get('token')]
            if len(tokens) != len(test_cases):
                raise ValueError(f"Expected {len(test_cases)} tokens from Judge0 batch, got {len(tokens)}")
        except Exception as exc:
            logger.error(f"Failed to submit batch to Judge0: {exc}")
            return [
                ExecutionResult(
                    status=SubmissionStatus.INTERNAL_ERROR,
                    execution_time=0.0,
                    memory_usage=0,
                    error_message=f"Judge0 batch error: {str(exc)}",
                )
                for _ in test_cases
            ]

        tokens_param = ",".join(tokens)
        poll_url = f"{self.base_url}/submissions/batch?tokens={tokens_param}&base64_encoded=true"

        for _ in range(20):
            time.sleep(0.5)
            try:
                poll_resp = requests.get(poll_url, headers=self._get_headers(), timeout=10.0)
                poll_resp.raise_for_status()
                items = poll_resp.json().get('submissions', [])
                if len(items) == len(tokens) and all(
                    (item.get('status') or {}).get('id', 1) not in (1, 2)
                    for item in items
                ):
                    parsed = [self._parse_submission_response(item) for item in items]
                    # Stop at first compilation error so downstream reporting stays consistent
                    for idx, res in enumerate(parsed):
                        if res.status == SubmissionStatus.COMPILATION_ERROR:
                            return parsed[: idx + 1]
                    return parsed
            except Exception as exc:
                logger.warning(f"Error while polling Judge0 batch: {exc}")

        return [
            ExecutionResult(
                status=SubmissionStatus.INTERNAL_ERROR,
                execution_time=0.0,
                memory_usage=0,
                error_message="Batch evaluation timed out waiting for Judge0 worker.",
            )
            for _ in test_cases
        ]

