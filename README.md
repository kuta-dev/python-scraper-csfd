
# CSFD Netflix Scraper

A Python-based web scraper that extracts movie and TV show information from the Netflix section of [ČSFD.cz](https://www.csfd.cz). It collects titles, ratings, genres, release years, and direct links, outputting them in a structured format.

## Features

- Scrapes movie details including rating, title, country, genre, and year.
- Navigates through multiple pages of the ČSFD Netflix VOD section.
- Uses Playwright for browser automation to handle dynamic content.
- Utilizes BeautifulSoup for efficient HTML parsing.

## Prerequisites

- Python 3.9+
- [Virtualenv](https://virtualenv.pypa.io/en/latest/) (recommended)

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd python-scraper-csfd
   ```

2. **Set up a virtual environment:**
   ```bash
   virtualenv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install beautifulsoup4 playwright pytest-playwright
   ```

4. **Install Playwright browsers:**
   ```bash
   playwright install chromium
   ```

## Usage

You can configure the range of pages to scrape directly in `scraper-csfd-netflix.py` by modifying the following variables:

- `PAGE_PROCESSING_START`: The page number to start from.
- `PAGE_PROCESSING_END`: The page number to stop at (exclusive).

Run the scraper:
```bash
python scraper-csfd-netflix.py
```
The output will be printed to the console using a configurable separator (default is `;`), 
making it easy to pipe into a `.csv` file:

```
python scraper-csfd-netflix.py > results.csv
```


## Project Structure

- `scraper-csfd-netflix.py`: The main scraping script.
- `.venv/`: Python virtual environment.
- `README.md`: Project documentation.

## License

[MIT](https://choosealicense.com/licenses/mit/)

