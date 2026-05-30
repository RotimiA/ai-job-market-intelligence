from ai_job_market_intelligence.config import AppConfig


def test_default_keywords():
    config = AppConfig()
    assert config.keywords == ["ai engineer", "ml engineer"]


def test_default_max_results_per_source():
    config = AppConfig()
    assert config.max_results_per_source == 25


def test_overrides_apply():
    config = AppConfig(keywords=["data scientist"], max_results_per_source=5)
    assert config.keywords == ["data scientist"]
    assert config.max_results_per_source == 5
