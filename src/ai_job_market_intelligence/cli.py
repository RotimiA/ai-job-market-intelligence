from .config import AppConfig
from .pipeline import run_pipeline
import requests
import pandas as pd


def main() -> None:
    config = AppConfig()
    result = run_pipeline(config)
    
    url = "https://boards-api.greenhouse.io/v1/boards/anthropic/jobs"
    
    response = requests.get(url)
    jobs = response.json()["jobs"]
    
    df = pd.DataFrame(jobs)
    df.to_csv("jobs.csv", index=False)
    print(f"Saved {len(df)} jobs")
    
    print("AI Job Market Intelligence")
    print(result)
