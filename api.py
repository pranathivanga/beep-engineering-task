
from pathlib import Path

from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(
    title="Job Feed Search API",
    description="Search fresher-friendly job opportunities",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent
JOBS_FILE = BASE_DIR / "data" / "jobs.json"


@app.get("/")
def home():
    return {
        "message": "Welcome to Job Feed Search API",
        "docs": "/docs"
    }


@app.get("/jobs")
def get_jobs(
    city: str = None,
    q: str = None,
    fresher_only: bool = True
):
    jobs = load(str(JOBS_FILE))

    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )

    return {
        "count": len(results),
        "jobs": results
    }
