from trafilatura import sitemaps
import sys


def fetch_sitemap(url: str):
    return sitemaps.sitemap_search(url)


def main():
    if len(sys.argv) != 2:
        print("Usage: python sitemaps.py <sitemap_url>")
        return

    sitemap_url = sys.argv[1]
    page_urls = fetch_sitemap(sitemap_url)

    if page_urls:
        print("Found page URLs in sitemap:")
        for page_url in page_urls:
            print(page_url)
    else:
        print("No page URLs found in sitemap.")


if __name__ == "__main__":
    main()
