import os
import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md
from urllib.parse import urlparse

BASE_URL = "https://support.optisigns.com/api/v2/help_center/articles.json"
DEFAULT_OUTPUT_DIR = "output"


def extract_slug(html_url: str) -> str:
    return urlparse(html_url).path.split("/")[-1]


def html_to_markdown(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(["script", "style"]):
        tag.decompose()

    return md(str(soup), heading_style="ATX")


def save_article(article: dict, output_dir: str):
    title = article["title"]
    body = article["body"]
    url = article["html_url"]
    updated_at = article["updated_at"]

    filename = extract_slug(url)
    filepath = os.path.join(output_dir, f"{filename}.md")

    content_md = html_to_markdown(body)

    final_md = f"""---
title: "{title}"
url: {url}
updated_at: {updated_at}
---

# {title}

{content_md}
"""

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(final_md)

    print(f"Saved: {title}")


def main(output_dir: str = None):
    if output_dir is None:
        output_dir = DEFAULT_OUTPUT_DIR
    
    os.makedirs(output_dir, exist_ok=True)
    
    MAX_ARTICLES = 40  # Giới hạn số lượng bài viết
    url = BASE_URL
    total = 0

    while url and total < MAX_ARTICLES:
        res = requests.get(url).json()

        for article in res["articles"]:
            if total >= MAX_ARTICLES:
                break
                
            if article["draft"]:
                continue

            save_article(article, output_dir)
            total += 1
        
        if total < MAX_ARTICLES:
            url = res.get("next_page")
        else:
            url = None

    print(f"\nDone. Total articles saved: {total}")


if __name__ == "__main__":
    main()
