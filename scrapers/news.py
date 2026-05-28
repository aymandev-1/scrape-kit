"""Hacker News scraper — scrapes top headlines from news.ycombinator.com"""

import requests
from bs4 import BeautifulSoup
from rich.console import Console
from rich.progress import track

from scrapers.base import BaseScraper

console = Console()

HACKER_NEWS_URL = "https://news.ycombinator.com"


class NewsScraper(BaseScraper):
    name = "news"
    fields = ["rank", "title", "url", "points", "author", "comments"]

    def scrape(self, limit: int = 25) -> list[dict]:
        results = []
        page = 1

        while len(results) < limit:
            url = HACKER_NEWS_URL if page == 1 else f"{HACKER_NEWS_URL}/news?p={page}"

            console.print(f"[dim]Fetching page {page}...[/dim]")
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "lxml")
            rows = soup.select("tr.athing")

            if not rows:
                break

            for row in rows:
                if len(results) >= limit:
                    break

                rank_el = row.select_one("span.rank")
                title_el = row.select_one("span.titleline > a")

                if not title_el:
                    continue

                # Get the subtext row (next sibling tr)
                subtext_row = row.find_next_sibling("tr")
                subtext = subtext_row.select_one("td.subtext") if subtext_row else None

                points = "0"
                author = "unknown"
                comments = "0"

                if subtext:
                    score_el = subtext.select_one("span.score")
                    author_el = subtext.select_one("a.hnuser")
                    # Comments is the last <a> in subtext
                    links = subtext.select("a")

                    if score_el:
                        points = score_el.text.replace(" points", "").replace(" point", "")
                    if author_el:
                        author = author_el.text
                    if links:
                        last_link = links[-1].text
                        if "comment" in last_link:
                            comments = last_link.replace("\xa0comments", "").replace("\xa0comment", "")
                        elif last_link == "discuss":
                            comments = "0"

                results.append({
                    "rank": rank_el.text.rstrip(".") if rank_el else str(len(results) + 1),
                    "title": title_el.text.strip(),
                    "url": title_el.get("href", ""),
                    "points": points,
                    "author": author,
                    "comments": comments,
                })

            page += 1

        return results[:limit]
