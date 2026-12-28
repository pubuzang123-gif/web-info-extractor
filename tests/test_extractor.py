import pytest
import requests

from web_info_extractor.extractor import WebInfoExtractor


def test_extract_success(monkeypatch: pytest.MonkeyPatch) -> None:
    class MockResponse:
        text = "<html><head><title>Test</title></head><body></body></html>"
        url = "https://example.com/"

        def raise_for_status(self) -> None:
            pass

    def mock_get(url: str, timeout: float) -> MockResponse:
        assert url == "https://example.com"
        assert timeout == 10.0
        return MockResponse()

    monkeypatch.setattr(requests, "get", mock_get)

    extractor = WebInfoExtractor()
    result = extractor.extract("https://example.com")

    assert result == {"title": "Test", "links": []}


def test_extract_http_error(monkeypatch: pytest.MonkeyPatch) -> None:
    class MockResponse:
        url = "https://example.com/"

        def raise_for_status(self) -> None:
            raise requests.HTTPError("404 Not Found")

    def mock_get(url: str, timeout: float) -> MockResponse:
        return MockResponse()

    monkeypatch.setattr(requests, "get", mock_get)

    extractor = WebInfoExtractor()

    with pytest.raises(RuntimeError, match="Failed to fetch"):
        extractor.extract("https://example.com")


def test_extract_connection_error(monkeypatch: pytest.MonkeyPatch) -> None:
    def mock_get(url: str, timeout: float) -> None:
        raise requests.ConnectionError("Connection failed")

    monkeypatch.setattr(requests, "get", mock_get)

    extractor = WebInfoExtractor()

    with pytest.raises(RuntimeError, match="Failed to fetch"):
        extractor.extract("https://example.com")


def test_custom_timeout(monkeypatch: pytest.MonkeyPatch) -> None:
    class MockResponse:
        text = "<html><title>Timeout Test</title></html>"
        url = "https://example.com/"

        def raise_for_status(self) -> None:
            pass

    def mock_get(url: str, timeout: float) -> MockResponse:
        assert timeout == 5.0
        return MockResponse()

    monkeypatch.setattr(requests, "get", mock_get)

    extractor = WebInfoExtractor(timeout=5.0)
    result = extractor.extract("https://example.com")

    assert result["title"] == "Timeout Test"
