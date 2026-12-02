# Books Scraper

A Scrapy project that collects book listings from [Books to Scrape](https://books.toscrape.com/). The `bookspider` spider visits the catalog pages and follows pagination links.

For each book, it extracts:

- `name` — book title
- `price` — displayed price
- `url` — product link as provided by the site (usually relative)

## Requirements

- Python 3
- Scrapy

Install Scrapy if it is not already available:

```powershell
python -m pip install scrapy
```

## Run the spider

From the project directory, run:

```powershell
scrapy crawl bookspider -O books.json
```

This writes the scraped records to `books.json`, replacing that file if it already exists. To export as CSV instead:

```powershell
scrapy crawl bookspider -O books-output.csv
```

The project observes the site's `robots.txt` rules and uses one concurrent request per domain with a one-second download delay.

## Project layout

```text
scrapy.cfg
scraper/
  settings.py
  items.py
  pipelines.py
  middlewares.py
  spiders/
    bookspider.py
    books.csv
```

`scraper/spiders/books.csv` is an existing CSV of book records. Running the commands above creates a separate output file in the project directory.
