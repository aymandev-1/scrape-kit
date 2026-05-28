"""Product scraper — scrapes book listings from books.toscrape.com (demo site)."""

import requests
from bs4 import BeautifulSoup
from rich.console import Console

from scrapers.base import BaseScraper

console = Console()

BASE_URL = "https://books.toscrape.com"

RATING_MAP = {
    "One": "1/5",
    "Two": "2/5",
    "Three": "3/5",
    "Four": "4/5",
    "Five": "5/5",
}


class ProductScraper(BaseScraper):
    name = "products"
    fields = ["title", "price", "rating", "availability", "url"]

    def scrape(self, limit: int = 25) -> list[dict]:
        results = []
        page = 1

        while len(results) < limit:
            url = (
                f"{BASE_URL}/catalogue/page-{page}.html"
                if page > 1
                else f"{BASE_URL}/catalogue/page-1.html"
            )

            console.print(f"[dim]Fetching page {page}...[/dim]")

            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 404:
                    break
                response.raise_for_status()
            except requests.RequestException:
                break

            soup = BeautifulSoup(response.text, "lxml")
            articles = soup.select("article.product_pod")

            if not articles:
                break

            for article in articles:
                if len(results) >= limit:
                    break

                title_el = article.select_one("h3 > a")
                price_el = article.select_one("p.price_color")
                rating_el = article.select_one("p.star-rating")
                stock_el = article.select_one("p.instock")

                if not title_el:
                    continue

                # Get rating from class name
                rating = "N/A"
                if rating_el:
                    classes = rating_el.get("class", [])
                    for cls in classes:
                        if cls in RATING_MAP:
                            rating = RATING_MAP[cls]
                            break

                # Get availability
                availability = "Unknown"
                if stock_el:
                    availability = stock_el.text.strip()

                results.append({
                    "title": title_el.get("title", title_el.text.strip()),
                    "price": price_el.text.strip() if price_el else "N/A",
                    "rating": rating,
                    "availability": availability,
                    "url": f"{BASE_URL}/catalogue/{title_el.get('href', '').lstrip('../')}",
                })

            page += 1

        return results[:limit]
