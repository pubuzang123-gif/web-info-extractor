import argparse

from web_info_extractor.extractor import WebInfoExtractor


def main() -> None:
    """Run the web information extractor from the command line."""
    parser = argparse.ArgumentParser(
        description="Extract a web page title and its links."
    )
    parser.add_argument("url", help="URL of the web page to extract")

    args = parser.parse_args()

    extractor = WebInfoExtractor()

    try:
        result = extractor.extract(args.url)
    except RuntimeError as exc:
        parser.exit(1, f"Error: {exc}\n")

    print(f"Title: {result['title']}")
    print("Links:")
    for link in result["links"]:
        print(link)


if __name__ == "__main__":
    main()
