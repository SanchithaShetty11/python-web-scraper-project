"""Basic usage example of the web scraper application."""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.web_scraper import WebScraper, DataProcessor, DataValidator
from src.web_scraper.utils import setup_logging, load_config

# Configure logging
setup_logging()

# Load environment configuration
load_config()


def main():
    """Run a basic web scraping example."""
    print("=" * 60)
    print("Web Scraper Example")
    print("=" * 60)

    # Initialize components
    scraper = WebScraper(timeout=10)
    processor = DataProcessor()
    validator = DataValidator()

    # Example URLs to scrape
    example_urls = [
        "https://example.com",
        "https://example.org",
    ]

    print(f"\nScraping {len(example_urls)} URLs...")
    print("-" * 60)

    try:
        # Scrape multiple URLs
        results = scraper.fetch_multiple(example_urls)

        for url, content in results.items():
            if content:
                print(f"\nProcessing: {url}")

                # Process the scraped content
                processed_data = processor.pipeline(content)

                # Validate the processed data
                is_valid = validator.validate(processed_data["raw_data"])

                # Display results
                print(f"  Status: {'✓ Valid' if is_valid else '✗ Invalid'}")
                print(f"  Items found: {processed_data['count']}")
                print(f"  Types: {processed_data['summary']['unique_types']}")

                if processed_data["raw_data"]:
                    print("  Sample data:")
                    for item in processed_data["raw_data"][:3]:
                        print(f"    - {item['type']}: {item['value'][:50]}")

            else:
                print(f"\nFailed to scrape: {url}")

    except Exception as e:
        print(f"Error: {str(e)}")

    finally:
        scraper.close()
        print("\n" + "=" * 60)
        print("Example completed")
        print("=" * 60)


if __name__ == "__main__":
    main()
