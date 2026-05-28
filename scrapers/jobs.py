"""Remote job scraper — scrapes remote job listings from RemoteOK."""

import requests
from rich.console import Console

from scrapers.base import BaseScraper

console = Console()

REMOTEOK_API = "https://remoteok.com/api"


class JobScraper(BaseScraper):
    name = "jobs"
    fields = ["title", "company", "location", "tags", "salary", "url", "date"]

    def scrape(self, limit: int = 25) -> list[dict]:
        console.print("[dim]Fetching remote jobs...[/dim]")

        headers = {
            "User-Agent": "ScrapeKit/1.0 (github.com/aymandev-1/scrape-kit)"
        }

        response = requests.get(REMOTEOK_API, headers=headers, timeout=15)
        response.raise_for_status()

        data = response.json()

        # First item is metadata, skip it
        jobs_raw = data[1:] if len(data) > 1 else []

        results = []
        for job in jobs_raw[:limit]:
            # Build salary string
            salary = ""
            if job.get("salary_min") and job.get("salary_max"):
                salary = f"${job['salary_min']:,} - ${job['salary_max']:,}"
            elif job.get("salary_min"):
                salary = f"${job['salary_min']:,}+"

            results.append({
                "title": job.get("position", "Unknown"),
                "company": job.get("company", "Unknown"),
                "location": job.get("location", "Remote"),
                "tags": ", ".join(job.get("tags", [])[:5]),
                "salary": salary or "Not listed",
                "url": f"https://remoteok.com/remote-jobs/{job.get('slug', '')}",
                "date": job.get("date", "")[:10],
            })

        return results
