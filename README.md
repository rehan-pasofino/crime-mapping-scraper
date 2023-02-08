# CrimeMapping.com Scraper

Scrapes crime incident data from CrimeMapping.com; includes a small installable Python module.

## Tech stack

beautifulsoup4, pandas, selenium

## Layout

- `Crime Mapping Notebook.ipynb`
- `Crime Mapping.ipynb`
- `crimeMapping.py`
- `crime_mapping_pkg/`

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # add your own credentials
```

## Notes

Scraped data, spreadsheets, credentials and run output are intentionally not included. Client, site-account and spreadsheet identifiers were replaced with placeholders; supply your own through environment variables.
