import requests

from web_info_extractor.parser import parse_html


class WebInfoExtractor:
    """Fetch web pages and extract their information."""

    def __init__(self, timeout: float = 10.0) -> None:
        self.timeout = timeout

    def extract(self, url: str) -> dict[str, str | list[str]]:
        """Fetch a URL and return its title and links."""
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise RuntimeError(f"Failed to fetch {url}: {exc}") from exc

        return parse_html(response.text, response.url or url)
