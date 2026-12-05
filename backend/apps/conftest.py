import pytest


@pytest.fixture(autouse=True)
def _default_dev_execution_engine(settings):
    """Ensure pytest uses DevFallbackEngine unless a test overrides EXECUTION_ENGINE."""
    settings.EXECUTION_ENGINE = 'dev'
    settings.ALLOW_DEV_EXECUTION_ENGINE = True
