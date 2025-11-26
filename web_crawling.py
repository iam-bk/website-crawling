from trafilatura.spider import focused_crawler, is_still_navigation
import sys
from time import sleep


def find_pages(start_url):
    to_visit, known_links = focused_crawler(start_url, max_seen_urls=10)
    return to_visit, known_links


def main():
    if len(sys.argv) != 2:
        print("Usage: python web_crawling.py <start_url>")
        return

    start_url = sys.argv[1]
    to_visit, known_links = find_pages(start_url)

    while is_still_navigation(to_visit):
        sleep(1)

    print(known_links)


if __name__ == "__main__":
    main()
