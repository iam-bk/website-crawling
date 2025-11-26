from trafilatura import feeds
import sys

def fetch_feed(url: str):
    return feeds.find_feed_urls(url)

def main():
    if len(sys.argv) != 2:
        print("Usage: python feeds.py <website_url>")
        return

    website_url = sys.argv[1]
    feed_urls = fetch_feed(website_url)

    if feed_urls:
        print("Found feed URLs:")
        for feed_url in feed_urls:
            print(feed_url)
    else:
        print("No feed URLs found.")
        
if __name__ == "__main__":
    main()
