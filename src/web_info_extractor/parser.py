from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup


def parse_html(html: str, base_url: str) -> dict[str, str | list[str]]:
    """Extract the page title and unique valid HTTP(S) links from HTML."""
    soup = BeautifulSoup(html, "html.parser")

    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else ""

    links: list[str] = []
    seen: set[str] = set()

    for tag in soup.find_all("a", href=True):
        href = tag["href"].strip()
        original_url = urlparse(href)

        if original_url.scheme:
            if original_url.scheme not in {"http", "https"}:
                continue
            if not original_url.netloc:
                continue

        absolute_url = urljoin(base_url, href)
        parsed_url = urlparse(absolute_url)

        if parsed_url.scheme not in {"http", "https"}:
            continue

        if not parsed_url.netloc:
            continue

        if absolute_url not in seen:
            seen.add(absolute_url)
            links.append(absolute_url)

    return {
        "title": title,
        "links": links,
    }
