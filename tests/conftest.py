import pytest

from ai_job_market_intelligence.config import AppConfig


@pytest.fixture
def default_config() -> AppConfig:
    return AppConfig()
