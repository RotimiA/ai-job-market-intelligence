from ai_job_market_intelligence.config import AppConfig
from ai_job_market_intelligence.pipeline import run_pipeline


def test_run_pipeline_returns_ready_status(default_config: AppConfig):
    result = run_pipeline(default_config)
    assert result["status"] == "ready"


def test_run_pipeline_echoes_config():
    config = AppConfig(keywords=["mlops"], max_results_per_source=3)
    result = run_pipeline(config)
    assert result["tracked_keywords"] == ["mlops"]
    assert result["max_results_per_source"] == 3
