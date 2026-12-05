"""
Execution engine factory.
Selects Judge0 or the local dev engine via the explicit EXECUTION_ENGINE setting.
"""
from django.conf import settings

from .base import AbstractExecutionEngine
from .dev_engine import DevFallbackEngine
from .judge0 import Judge0Engine


def get_execution_engine() -> AbstractExecutionEngine:
    mode = getattr(settings, 'EXECUTION_ENGINE', 'judge0').lower()

    if mode == 'dev':
        return DevFallbackEngine()

    judge0 = Judge0Engine()
    if judge0.is_available():
        return judge0

    if mode == 'auto':
        return DevFallbackEngine()

    raise RuntimeError('Code execution service temporarily unavailable.')

