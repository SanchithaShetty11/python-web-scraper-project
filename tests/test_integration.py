"""Integration tests for the web scraper application."""

import pytest
from unittest.mock import patch, MagicMock

from src.web_scraper.scraper import WebScraper
from src.web_scraper.processor import DataProcessor
from src.web_scraper.validator import DataValidator


@pytest.mark.integration
class TestIntegration:
    """Integration tests for the complete scraping pipeline."""

    @patch("requests.Session.get")
    def test_scrape_and_process(self, mock_get):
        """Test complete scraping and processing pipeline."""
        # Mock the response
        html_content = (
            "<html><body>"
            "Contact support@example.com or visit https://example.com"
            "</body></html>"
        )

        mock_response = MagicMock()
        mock_response.text = html_content
        mock_get.return_value = mock_response

        # Initialize components
        scraper = WebScraper()
        processor = DataProcessor()
        validator = DataValidator()

        # Execute pipeline
        raw_html = scraper.fetch_url("https://example.com")
        processed = processor.pipeline(raw_html)

        # Validate results
        assert validator.validate(processed["raw_data"])
        assert processed["count"] > 0

    @patch("requests.Session.get")
    def test_scrape_process_validate(self, mock_get):
        """Test scrape, process, and validate workflow."""
        mock_response = MagicMock()
        mock_response.text = (
            "Email: admin@test.com, "
            "Website: https://test.com/page"
        )
        mock_get.return_value = mock_response

        scraper = WebScraper()
        processor = DataProcessor()
        validator = DataValidator()

        # Pipeline execution
        html = scraper.fetch_url("https://test.com")
        processed = processor.pipeline(html)

        # Validation
        is_valid = validator.validate(processed["raw_data"])
        assert is_valid

        # Assertions
        assert processed["count"] > 0
        assert "by_type" in processed

    @patch("requests.Session.get")
    def test_error_handling_in_pipeline(self, mock_get):
        """Test error handling across pipeline."""
        import requests

        # Simulate connection error
        mock_get.side_effect = requests.ConnectionError(
            "Connection failed"
        )

        scraper = WebScraper()

        with pytest.raises(requests.RequestException):
            scraper.fetch_url("https://invalid.example.com")

    def test_validator_with_processor_output(self):
        """Test validator with actual processor output."""
        processor = DataProcessor()
        validator = DataValidator()

        # Process sample data
        sample_html = (
            "<p>Email test@domain.com, URL: "
            "https://domain.com/page</p>"
        )
        processed = processor.pipeline(sample_html)

        # Validate processed data
        assert validator.validate(processed["raw_data"])

    @patch("requests.Session.get")
    def test_multiple_urls_processing(self, mock_get):
        """Test processing data from multiple URLs."""
        mock_response = MagicMock()
        mock_response.text = "Contact: info@test.com"
        mock_get.return_value = mock_response

        scraper = WebScraper()
        processor = DataProcessor()
        validator = DataValidator()

        urls = [
            "https://test1.com",
            "https://test2.com",
            "https://test3.com",
        ]

        # Fetch and process
        results = scraper.fetch_multiple(urls)
        all_processed = []

        for url, content in results.items():
            if content:
                processed = processor.pipeline(content)
                all_processed.append(processed)

        # Validate all results
        for processed in all_processed:
            assert validator.validate(processed["raw_data"])

        assert len(all_processed) > 0


@pytest.mark.integration
class TestPipelineComponents:
    """Test interactions between pipeline components."""

    def test_processor_output_format(self):
        """Test that processor output matches expected format."""
        processor = DataProcessor()

        data = processor.pipeline("<a href='mailto:test@test.com'>Contact</a>")

        # Check required keys
        assert "count" in data
        assert "by_type" in data
        assert "raw_data" in data
        assert "summary" in data

        # Check data types
        assert isinstance(data["count"], int)
        assert isinstance(data["by_type"], dict)
        assert isinstance(data["raw_data"], list)
        assert isinstance(data["summary"], dict)

    def test_validator_with_processor_output(self):
        """Test complete data flow with validation."""
        processor = DataProcessor()
        validator = DataValidator()

        sample_data = processor.extract_data(
            "Email: test@example.com, Site: https://example.com"
        )

        assert validator.validate(sample_data)
        assert all(
            validator.validate_email(item["value"])
            if item["type"] == "email"
            else validator.validate_url(item["value"])
            if item["type"] == "url"
            else True
            for item in sample_data
        )
