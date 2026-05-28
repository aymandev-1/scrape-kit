"""
ScrapeKit — A Python web scraping toolkit with ready-made scrapers.
Built by aymandev
"""

import argparse
import sys

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from scrapers.news import NewsScraper
from scrapers.jobs import JobScraper
from scrapers.products import ProductScraper

console = Console()

SCRAPERS = {
    "news": {
        "class": NewsScraper,
        "description": "Scrape top headlines from Hacker News",
    },
    "jobs": {
        "class": JobScraper,
        "description": "Scrape remote job listings from RemoteOK",
    },
    "products": {
        "class": ProductScraper,
        "description": "Scrape product listings from Books to Scrape (demo site)",
    },
}


def show_banner():
    console.print(
        Panel(
            "[bold cyan]ScrapeKit[/bold cyan] — Web Scraping Toolkit\n"
            "[dim]Built by aymandev • github.com/aymandev-1[/dim]",
            border_style="cyan",
        )
    )


def list_scrapers():
    table = Table(title="Available Scrapers", border_style="cyan")
    table.add_column("Name", style="bold cyan")
    table.add_column("Description", style="white")

    for name, info in SCRAPERS.items():
        table.add_row(name, info["description"])

    console.print(table)


def main():
    parser = argparse.ArgumentParser(
        description="ScrapeKit — A Python web scraping toolkit",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "scraper",
        nargs="?",
        choices=list(SCRAPERS.keys()),
        help="Which scraper to run (news, jobs, products)",
    )
    parser.add_argument(
        "-o", "--output",
        choices=["csv", "json", "both"],
        default="both",
        help="Output format (default: both)",
    )
    parser.add_argument(
        "-n", "--limit",
        type=int,
        default=25,
        help="Max number of items to scrape (default: 25)",
    )
    parser.add_argument(
        "-l", "--list",
        action="store_true",
        help="List all available scrapers",
    )

    args = parser.parse_args()

    show_banner()

    if args.list or not args.scraper:
        list_scrapers()
        if not args.scraper:
            console.print("\n[dim]Usage: python main.py <scraper> [-o csv|json|both] [-n limit][/dim]")
        return

    scraper_info = SCRAPERS[args.scraper]
    console.print(f"\n[bold]Running:[/bold] {scraper_info['description']}")
    console.print(f"[dim]Output: {args.output} | Limit: {args.limit}[/dim]\n")

    scraper = scraper_info["class"]()

    try:
        results = scraper.scrape(limit=args.limit)

        if not results:
            console.print("[yellow]No results found.[/yellow]")
            return

        console.print(f"[green]✓ Scraped {len(results)} items[/green]\n")

        # Display preview
        scraper.preview(results[:5])

        # Save output
        if args.output in ("csv", "both"):
            path = scraper.save_csv(results)
            console.print(f"[green]✓ Saved CSV:[/green] {path}")

        if args.output in ("json", "both"):
            path = scraper.save_json(results)
            console.print(f"[green]✓ Saved JSON:[/green] {path}")

    except KeyboardInterrupt:
        console.print("\n[yellow]Scraping cancelled.[/yellow]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        sys.exit(1)


if __name__ == "__main__":
    main()
