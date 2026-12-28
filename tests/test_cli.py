import runpy
import sys

import requests


def test_cli_success(monkeypatch, capsys):
    class MockResponse:
        text = """
        <html>
            <head><title>Test Page</title></head>
            <body><a href="https://example.com/about">About</a></body>
        </html>
        """
        url = "https://example.com"

        def raise_for_status(self):
            pass

    monkeypatch.setattr(requests, "get", lambda *args, **kwargs: MockResponse())
    monkeypatch.setattr(
        sys,
        "argv",
        ["web-info-extractor", "https://example.com"],
    )

    runpy.run_module("web_info_extractor.cli", run_name="__main__")

    captured = capsys.readouterr()
    assert "Title: Test Page" in captured.out
    assert "Links:" in captured.out
    assert "https://example.com/about" in captured.out


def test_cli_fetch_error(monkeypatch):
    def mock_get(*args, **kwargs):
        raise requests.ConnectionError("Connection failed")

    monkeypatch.setattr(requests, "get", mock_get)
    monkeypatch.setattr(
        sys,
        "argv",
        ["web-info-extractor", "https://example.com"],
    )

    try:
        runpy.run_module("web_info_extractor.cli", run_name="__main__")
    except SystemExit as exc:
        assert exc.code == 1
    else:
        raise AssertionError("CLI should exit with status code 1")


def test_cli_module_import_without_running_main():
    runpy.run_module(
        "web_info_extractor.cli",
        run_name="web_info_extractor.cli_test",
    )
