from web_info_extractor.parser import parse_html


def test_parse_title_and_links() -> None:
    html = """
    <html>
        <head><title>Test Page</title></head>
        <body>
            <a href="/about">About</a>
            <a href="https://example.org">External</a>
        </body>
    </html>
    """

    result = parse_html(html, "https://example.com")

    assert result["title"] == "Test Page"
    assert result["links"] == [
        "https://example.com/about",
        "https://example.org",
    ]


def test_missing_title() -> None:
    html = '<html><body><a href="/about">About</a></body></html>'

    result = parse_html(html, "https://example.com")

    assert result["title"] == ""


def test_no_valid_links() -> None:
    html = """
    <html>
        <head><title>No Links</title></head>
        <body>
            <a href="javascript:void(0)">JavaScript</a>
            <a href="mailto:test@example.com">Email</a>
        </body>
    </html>
    """

    result = parse_html(html, "https://example.com")

    assert result["links"] == []


def test_duplicate_links() -> None:
    html = """
    <html>
        <body>
            <a href="/about">First</a>
            <a href="/contact">Second</a>
            <a href="/about">Duplicate</a>
        </body>
    </html>
    """

    result = parse_html(html, "https://example.com")

    assert result["links"] == [
        "https://example.com/about",
        "https://example.com/contact",
    ]


def test_invalid_absolute_urls() -> None:
    html = """
    <html>
        <body>
            <a href="https:///missing-host">Missing host</a>
            <a href="ftp://example.com/file">FTP</a>
            <a href="https://example.org/valid">Valid</a>
        </body>
    </html>
    """

    result = parse_html(html, "https://example.com")

    assert result["links"] == ["https://example.org/valid"]


def test_invalid_scheme_from_base_url():
    html = '<a href="relative">Relative</a>'

    result = parse_html(html, "mailto:user@example.com")

    assert result["links"] == []


def test_missing_netloc_from_base_url():
    html = '<a href="/path">Path</a>'

    result = parse_html(html, "http:///missing-host")

    assert result["links"] == []
