# 🕷️ ScrapeKit

A Python web scraping toolkit with 3 ready-made scrapers and a clean CLI. Scrape news, jobs, and products — output to CSV or JSON.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-4.12+-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Included Scrapers

| Scraper | Source | Data Collected |
|---------|--------|----------------|
| `news` | Hacker News | Headlines, URLs, points, authors, comments |
| `jobs` | RemoteOK | Job titles, companies, salaries, tags, locations |
| `products` | Books to Scrape | Book titles, prices, ratings, availability |

---

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/aymandev-1/scrape-kit.git
cd scrape-kit

# Install dependencies
pip install -r requirements.txt

# Run a scraper
python main.py news
python main.py jobs
python main.py products
```

---

## 📖 Usage

```bash
# Basic usage
python main.py <scraper>

# Specify output format
python main.py news -o csv
python main.py news -o json
python main.py news -o both      # default

# Limit results
python main.py jobs -n 10

# List available scrapers
python main.py -l
```

### Examples

```bash
# Scrape 50 Hacker News headlines, save as CSV only
python main.py news -n 50 -o csv

# Scrape 10 remote job listings, save as JSON
python main.py jobs -n 10 -o json

# Scrape 100 book products, save both formats
python main.py products -n 100
```

---

## 📂 Output

All scraped data is saved to the `output/` directory:

```
output/
├── news_20260528_143022.csv
├── news_20260528_143022.json
├── jobs_20260528_143055.csv
├── jobs_20260528_143055.json
├── products_20260528_143110.csv
└── products_20260528_143110.json
```

### Sample Output — News (JSON)

```json
[
  {
    "rank": "1",
    "title": "Show HN: I built a tool to automate code reviews",
    "url": "https://example.com/article",
    "points": "342",
    "author": "techdev",
    "comments": "128"
  }
]
```

### Sample Output — Jobs (CSV)

```
title,company,location,tags,salary,url,date
Senior Python Dev,TechCorp,Remote,"python, backend, api","$120,000 - $160,000",https://remoteok.com/...,2026-05-28
```

---

## 🏗️ Project Structure

```
scrape-kit/
├── main.py              # CLI entry point
├── requirements.txt     # Dependencies
├── .gitignore
├── output/              # Scraped data (auto-created)
└── scrapers/
    ├── __init__.py
    ├── base.py          # Base scraper class (CSV/JSON/preview)
    ├── news.py          # Hacker News scraper
    ├── jobs.py          # RemoteOK job scraper
    └── products.py      # Books to Scrape product scraper
```

---

## 🔧 Adding Your Own Scraper

Create a new file in `scrapers/` and extend `BaseScraper`:

```python
from scrapers.base import BaseScraper

class MyScraper(BaseScraper):
    name = "my_scraper"
    fields = ["title", "url", "price"]

    def scrape(self, limit=25):
        results = []
        # Your scraping logic here
        return results
```

Then register it in `main.py`:

```python
from scrapers.my_scraper import MyScraper

SCRAPERS["my_scraper"] = {
    "class": MyScraper,
    "description": "Scrapes data from example.com",
}
```

---

## ⚠️ Responsible Use

- Respect `robots.txt` and rate limits
- Don't overload servers with rapid requests
- Only scrape publicly available data
- Check a site's terms of service before scraping

---

## 📄 License

MIT License — feel free to use, modify, and distribute.

---

**Built by [aymandev](https://github.com/aymandev-1)**
