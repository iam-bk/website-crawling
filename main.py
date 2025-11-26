from trafilatura import fetch_url, extract, extract_metadata, bare_extraction
from trafilatura.settings import Extractor
from trafilatura.meta import reset_caches
from lxml import html

class TextFormat:
    PLAIN = "plain"
    XML = "xml"
    MARKDOWN = "markdown"
    JSON = "json"


def extract_text(url, format: TextFormat = TextFormat.PLAIN) -> str:
    downloaded = fetch_url(url)
    if not downloaded:
        return ""

    if format == TextFormat.PLAIN:
        return extract(downloaded)
    elif format == TextFormat.XML:
        return extract(downloaded, output_format="xml")
    elif format == TextFormat.MARKDOWN:
        return extract(downloaded, output_format="markdown")
    elif format == TextFormat.JSON:
        return extract(downloaded, output_format="json")
    else:
        raise ValueError(f"Unsupported format: {format}")


def main():
    # url = "https://www.zepic.com/"
    # downloaded = fetch_url(url=url)
    # markdown_content = extract(
    #     downloaded,
    #     output_format="markdown",
    #     include_comments=False,
    #     include_tables=False,
    #     include_links=False,
    #     include_formatting=True,
    #     include_images=True,
    #     favor_precision=True,
    # )
    # print(markdown_content)

    # ### Language Detection

    # url = "https://www.dinamalar.com/"

    # tamil_content = extract(downloaded, url=url, target_language="ta")
    # print(tamil_content)

    # ## Optimizing For Speed
    # url = "https://www.zepic.com/"
    # downloaded = fetch_url(url=url)
    # result = extract(
    #     downloaded, include_comments=False, include_tables=False, no_fallback=True
    # )
    # print(result)

    # # Adjusting Extraction Settings
    # options = Extractor()
    # options.format = "markdown"
    # options.links = False
    # options.images = False
    # options.source = "Zepic Website"
    # url = "https://www.zepic.com/"
    # downloaded = fetch_url(url=url)
    # result = extract(downloaded, options=options)
    # print(result)
    
    # # Freeing up Memory 
    # reset_caches()
    
    # # Raw Extraction
    # url = "https://www.zepic.com/"
    # downloaded = fetch_url(url=url)
    # raw_data = bare_extraction(downloaded)
    # print(raw_data.body)
    
    # Parsing already downloaded content
    html_doc = """
    <html>
        <head><title>Test Page</title></head>
        <body><p>This is a test page.</p></body>
    </html>
    """
    tree = html.fromstring(html_doc)
    print(extract(tree))
    
    


if __name__ == "__main__":
    main()
