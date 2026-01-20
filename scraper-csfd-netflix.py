# Scrapes and prints ratings from CSFD's Netflix section

from playwright.sync_api import sync_playwright, Playwright
from bs4 import BeautifulSoup

BROWSER_HEADLESS = True
URL_CSFD_CZ = "https://www.csfd.cz"
URL_VOD_NETFLIX = "/vod/netflix/"
URL_VOD_NETFLIX_PAGE = URL_VOD_NETFLIX + "?page="
PAGE_PROCESSING_START=1
PAGE_PROCESSING_END=3
SEPARATOR = ";"

def get_movie_rating(browser, url):
    page_detail = browser.new_page()
    try:
        page_detail.goto(url)
    except:
        print("Error")

    rating = page_detail.locator('.film-rating-average').first.all_inner_texts()
    page_detail.wait_for_timeout(1000)
    page_detail.close()
    return rating[0].strip()


def get_movie_genres(html):
    soup = BeautifulSoup(html, 'html.parser')
    soup.span.decompose()
    return soup.text


def get_movies_on_page(page, url):
    try:
        page.goto(url)
    except:
        print("Error")
    page.wait_for_timeout(500)
    return page.locator("article.article-poster-78").all()


def scrap(playwright: Playwright):
        browser = playwright.chromium.launch(headless=BROWSER_HEADLESS)

        for page_number in range(PAGE_PROCESSING_START, PAGE_PROCESSING_END):
            print("PAGE ... " + str(page_number))
            page = browser.new_page()
            articles = get_movies_on_page(page, URL_CSFD_CZ + URL_VOD_NETFLIX_PAGE + str(page_number))
            index = 0

            for article in articles:
                index += 1
                title = article.locator("a.film-title-name").all_inner_texts()
                country = article.locator("span.info-country").all_inner_texts()
                movie_genres = get_movie_genres(article.locator("p.film-origins-genres").locator("span.info").inner_html())
                year = article.locator("span.info").all_inner_texts()[0]
                detail_page_url = URL_CSFD_CZ + article.locator("a.film-title-name").get_attribute('href')
                movie_id = detail_page_url.split("/")[-3].split("-")[0]

                rating = get_movie_rating(browser, detail_page_url)
                print(rating + SEPARATOR + movie_id + SEPARATOR + title[0] + SEPARATOR + country[0] + SEPARATOR + movie_genres + SEPARATOR + year + SEPARATOR + detail_page_url)

                # if index > 1:
                #     break

            page.close()

        browser.close()


with sync_playwright() as playwright:
    scrap(playwright)
