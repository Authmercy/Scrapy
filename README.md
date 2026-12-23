# Books Crawler

A web scraping project built with **Scrapy** that extracts book data from [books.toscrape.com](https://books.toscrape.com/) — a sandbox site designed for practicing web scraping.

The project crawls book listing pages, extracts structured data for each book, and includes a pandas-based pipeline to clean and export the results.

---

## Features

- Crawls up to **3 pages** of book listings (configurable)
- Extracts the following fields per book:
  | Field | Description |
  |---|---|
  | `title` | Book title |
  | `price` | Price in GBP (e.g. `£51.77`) |
  | `availability` | Stock status |
  | `rating` | Star rating (One–Five) |
  | `product_url` | Link to the book's detail page |
  | `image_url` | Link to the book's cover image |
  | `page_url` | URL of the listing page it was found on |
- Exports data in **CSV**, **JSON**, and **JSONL** formats
- Includes a **data cleaning script** (pandas) that:
  - Strips and normalizes text fields
  - Converts prices to floats
  - Maps textual ratings to numeric values (1–5)
  - Removes duplicates by title
  - Exports a clean CSV

---

## Project Structure

```
Dc/
├── requirements.txt          # Python dependencies
├── scrapy.cfg                # Scrapy project config (inside books_crawler/)
└── books_crawler/
    ├── scrapy.cfg
    ├── books_crawler/
    │   ├── spiders/
    │   │   └── books_spider.py   # The scraping spider
    │   ├── items.py              # Item models
    │   ├── pipelines.py          # Item pipelines
    │   ├── settings.py           # Scrapy settings
    │   └── middlewares.py
    └── data/
        ├── raw/                  # Raw scraped output
        │   ├── books.csv
        │   ├── books.json
        │   └── books.jsonl
        ├── processed/            # Cleaned output
        │   └── books_processed.csv
        └── processed.py          # Data cleaning script (pandas)
```

---

## Installation

### Prerequisites

- Python 3.15+
- `pip`

### Setup

```bash
# Clone or navigate to the project directory
cd Dc

# Create a virtual environment
python3 -m venv .venv

# Activate it
source .venv/bin/activate      # macOS/Linux
# .venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt
```

---

## Usage

### 1. Run the Spider

Navigate to the Scrapy project directory and run:

```bash
cd books_crawler
scrapy crawl books -o ../data/raw/books.json
```

Other output formats are supported:

```bash
scrapy crawl books -o ../data/raw/books.csv
scrapy crawl books -o ../data/raw/books.jsonl
```

### 2. Clean the Data

After scraping, run the processing script to clean and export:

```bash
cd data
python processed.py
```

This reads `raw/books.json`, cleans the data, and writes `processed/books_processed.csv`.

---

## Configuration

The spider's behavior can be adjusted in `books_crawler/spiders/books_spider.py`:

| Setting | Default | Description |
|---|---|---|
| `start_urls` | `https://books.toscrape.com/` | Starting page |
| `max_pages` | `3` | Maximum pages to crawl |

Scrapy settings (throttling, robots.txt, etc.) are in `books_crawler/settings.py`.

---

## Data Fields

| Field | Type (after cleaning) | Example |
|---|---|---|
| `title` | string | `"A Light in the Attic"` |
| `price` | float | `51.77` |
| `availability` | string | `"in stock"` |
| `rating` | int (1–5) | `3` |
| `product_url` | string | `"https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"` |
| `image_url` | string | `"https://books.toscrape.com/media/cache/2c/da/2cdad67c44b002e7ead0cc35693c03e8.jpg"` |
| `page_url` | string | `"https://books.toscrape.com/catalogue/page-1.html"` |

---

## Tech Stack

- **Scrapy** 2.20 — web crawling framework
- **pandas** — data cleaning and export
- **Python** 3.15

---

## License

This project was created for educational purposes. The target site (books.toscrape.com) is intended for scraping practice.
