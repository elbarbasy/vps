from playwright.sync_api import sync_playwright
from config import QUERIES, SEARCH_FILTER, LIMIT


def build_queries():
    return [q + SEARCH_FILTER for q in QUERIES]


def main():
    print(f'Target: {LIMIT} tweets')
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('https://x.com/login')
        print('Silakan login ke akun X, lalu tekan Enter di terminal untuk melanjutkan.')
        input()
        for query in build_queries():
            print('Query:', query)
            search_url = 'https://x.com/search?q=' + query.replace(' ', '%20') + '&src=typed_query&f=live'
            page.goto(search_url)
            page.wait_for_timeout(5000)
        browser.close()


if __name__ == '__main__':
    main()
