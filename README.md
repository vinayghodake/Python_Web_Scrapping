# Python Web Scraping

A beginner-friendly Python project demonstrating how to fetch HTML, parse it with
BeautifulSoup, extract structured information, and save the result with Pandas.

## Important permission and safety note

This repository is a **generic educational template**. It does not contain a
live AmbitionBox scraper or data collected from AmbitionBox.

Before scraping any website:

1. Read its Terms of Service and `robots.txt`.
2. Obtain permission where required.
3. Scrape only pages and data you are authorized to access.
4. Keep request rates low and identify your client honestly.
5. Never bypass logins, CAPTCHAs, rate limits, or other access controls.
6. Do not publish personal, confidential, or restricted data.

The original project referenced AmbitionBox. Its current terms and permission
for automated collection have not been verified here, so the original
AmbitionBox-specific scraper is intentionally not included.

## Project structure

```text
python-web-scraping/
├── scraper.py
├── sample_data.csv
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to use

1. Open `scraper.py`.
2. Set `url` to a page on a website you own or are explicitly authorized to scrape.
3. Update `card_selector`, `name_selector`, and optionally `rating_selector`
   to match that page's HTML.
4. Run:

```bash
python scraper.py
```

The script saves extracted records to `scraped_data.csv`.

The included `sample_data.csv` contains **synthetic example data only**. It is
not scraped from a real website.

## Libraries used

- `requests` — sends HTTP requests
- `beautifulsoup4` — parses HTML
- `lxml` — HTML parser
- `pandas` — stores and exports tabular data

## Learning outcomes

- Sending HTTP GET requests
- Parsing HTML with CSS selectors
- Extracting text from HTML elements
- Handling request errors
- Creating a Pandas DataFrame
- Exporting data to CSV
