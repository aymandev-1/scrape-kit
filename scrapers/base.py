"""Base scraper class with shared CSV/JSON export and preview functionality."""

import csv
import json
import os
from abc import ABC, abstractmethod
from datetime import datetime

from rich.console import Console
from rich.table import Table

console = Console()


class BaseScraper(ABC):
    """Base class for all scrapers. Handles output and display."""

    name: str = "base"
    fields: list[str] = []

    def __init__(self):
        os.makedirs("output", exist_ok=True)

    @abstractmethod
    def scrape(self, limit: int = 25) -> list[dict]:
        """Scrape data and return a list of dicts."""
        pass

    def preview(self, results: list[dict], max_rows: int = 5):
        """Display a rich table preview of results."""
        if not results:
            return

        table = Table(title=f"{self.name} — Preview (first {min(max_rows, len(results))} results)", border_style="cyan")

        # Use fields or auto-detect from first result
        fields = self.fields or list(results[0].keys())
        for field in fields:
            table.add_column(field.replace("_", " ").title(), style="white", max_width=50)

        for row in results[:max_rows]:
            values = []
            for field in fields:
                val = str(row.get(field, ""))
                if len(val) > 50:
                    val = val[:47] + "..."
                values.append(val)
            table.add_row(*values)

        console.print(table)

    def save_csv(self, results: list[dict]) -> str:
        """Save results to a CSV file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = f"output/{self.name}_{timestamp}.csv"

        fields = self.fields or list(results[0].keys())

        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(results)

        return path

    def save_json(self, results: list[dict]) -> str:
        """Save results to a JSON file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = f"output/{self.name}_{timestamp}.json"

        with open(path, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)

        return path
