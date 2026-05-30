from pydantic import BaseModel, Field


class AppConfig(BaseModel):
    keywords: list[str] = Field(default_factory=lambda: ["ai engineer", "ml engineer"])
    max_results_per_source: int = 25

