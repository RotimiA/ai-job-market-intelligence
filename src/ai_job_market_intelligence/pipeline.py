from .config import AppConfig


def run_pipeline(config: AppConfig) -> dict[str, object]:
    """Placeholder pipeline for initial project structure."""
    return {
        "tracked_keywords": config.keywords,
        "max_results_per_source": config.max_results_per_source,
        "status": "ready",
    }

