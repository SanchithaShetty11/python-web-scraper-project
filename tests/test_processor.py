"""Unit tests for the data processor module."""

import pytest

from src.web_scraper.processor import DataProcessor


@pytest.fixture
def processor():
    """Create a DataProcessor instance for testing."""
    return DataProcessor()


class TestDataProcessor:
    """Test cases for DataProcessor class."""

    def test_initialization(self, processor):
        """Test DataProcessor initialization."""
        assert processor.processed_count == 0
        assert processor.error_count == 0

    def test_clean_text(self, processor):
        """Test text cleaning."""
        html_text = "<p>Hello   <b>World</b>  </p>"
        cleaned = processor.clean_text(html_text)

        assert "<p>" not in cleaned
        assert "<b>" not in cleaned
        assert "Hello World" in cleaned
        assert processor.processed_count == 1

    def test_extract_data(self, processor):
        """Test data extraction."""
        text = (
            "Contact us at support@example.com or visit "
            "https://example.com/docs"
        )
        extracted = processor.extract_data(text)

        assert len(extracted) > 0
        assert any(item["type"] == "email" for item in extracted)
        assert any(item["type"] == "url" for item in extracted)

    def test_transform_data(self, processor):
        """Test data transformation."""
        data = [
            {"type": "email", "value": "admin@example.com"},
            {"type": "email", "value": "support@example.com"},
            {"type": "url", "value": "https://example.com"},
            {"type": "url", "value": "https://example.org/docs"},
        ]

        transformed = processor.transform_data(data)

        assert transformed["count"] == 4
        assert transformed["by_type"] == {"email": 2, "url": 2}
        assert transformed["summary"]["total_items"] == 4
        assert transformed["summary"]["unique_types"] == ["email", "url"]

    def test_transform_data_with_missing_type_and_malformed_item(self, processor):
        """Default missing types and ignore non-dictionary records."""
        data = [
            {"value": "missing-type@example.com"},
            {},
            None,
            "malformed record",
            {"type": "url", "value": "https://example.com"},
        ]

        transformed = processor.transform_data(data)

        assert transformed["count"] == 3
        assert transformed["by_type"] == {"unknown": 2, "url": 1}
        assert transformed["summary"]["total_items"] == 3
        assert transformed["summary"]["unique_types"] == ["unknown", "url"]
        assert transformed["raw_data"][0]["type"] == "unknown"
        assert transformed["raw_data"][1]["type"] == "unknown"

    def test_pipeline(self, processor):
        """Test full processing pipeline."""
        html_content = (
            "<div>Visit https://example.com or email info@example.com</div>"
        )
        result = processor.pipeline(html_content)

        assert isinstance(result, dict)
        assert "count" in result
        assert "summary" in result
        assert processor.processed_count > 0

    def test_reset_counters(self, processor):
        """Test resetting counters."""
        processor.processed_count = 10
        processor.error_count = 5

        processor.reset_counters()

        assert processor.processed_count == 0
        assert processor.error_count == 0

    def test_empty_data_transformation(self, processor):
        """Test transformation of empty data."""
        result = processor.transform_data([])

        assert result["count"] == 0
        assert result["summary"]["total_items"] == 0
        assert result["summary"]["unique_types"] == []


@pytest.mark.unit
class TestDataProcessorUnit:
    """Additional unit tests for DataProcessor."""

    def test_extract_multiple_emails(self, processor):
        """Test extraction of multiple emails."""
        text = (
            "admin@site.com and support@site.com are valid contacts"
        )
        extracted = processor.extract_data(text)
        emails = [item for item in extracted if item["type"] == "email"]

        assert len(emails) >= 2

    def test_extract_urls_with_params(self, processor):
        """Test extraction of URLs with parameters."""
        text = "Visit https://example.com/page?id=123&type=test"
        extracted = processor.extract_data(text)
        urls = [item for item in extracted if item["type"] == "url"]

        assert len(urls) > 0
