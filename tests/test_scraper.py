"""Unit tests for the web scraper module."""

import pytest
from unittest.mock import patch, MagicMock

from src.web_scraper.scraper import WebScraper


@pytest.fixture
def scraper():
    """Create a WebScraper instance for testing."""
    return WebScraper(timeout=5, retries=2)


class TestWebScraper:
    """Test cases for WebScraper class."""

    def test_initialization(self, scraper):
        """Test WebScraper initialization."""
        assert scraper.timeout == 5
        assert scraper.retries == 2
        assert scraper.user_agent is not None

    def test_is_valid_url(self):
        """Test URL validation."""
        assert WebScraper._is_valid_url("https://example.com")
        assert WebScraper._is_valid_url("http://example.com")
        assert not WebScraper._is_valid_url("not-a-url")
        assert not WebScraper._is_valid_url("")

    @patch("requests.Session.get")
    def test_fetch_url_success(self, mock_get, scraper):
        """Test successful URL fetch."""
        mock_response = MagicMock()
        mock_response.text = "<html>Test content</html>"
        mock_get.return_value = mock_response

        result = scraper.fetch_url("https://example.com")
        assert result == "<html>Test content</html>"
        assert mock_get.called

    @patch("requests.Session.get")
    def test_fetch_url_invalid_url(self, mock_get, scraper):
        """Test fetch with invalid URL."""
        with pytest.raises(ValueError):
            scraper.fetch_url("not-a-valid-url")

    @patch("requests.Session.get")
    def test_fetch_url_request_error(self, mock_get, scraper):
        """Test fetch with request error."""
        import requests

        mock_get.side_effect = requests.RequestException("Connection error")

        with pytest.raises(requests.RequestException):
            scraper.fetch_url("https://example.com")

    @patch("requests.Session.get")
    def test_fetch_multiple(self, mock_get, scraper):
        """Test fetching multiple URLs."""
        mock_response = MagicMock()
        mock_response.text = "<html>Test content</html>"
        mock_get.return_value = mock_response

        urls = ["https://example1.com", "https://example2.com"]
        results = scraper.fetch_multiple(urls)

        assert len(results) == 2
        assert all(v is not None for v in results.values())

    def test_context_manager(self):
        """Test WebScraper as context manager."""
        with WebScraper() as scraper:
            assert scraper is not None
            assert scraper.session is not None

    def test_close(self, scraper):
        """Test closing the session."""
        scraper.close()
        # Session should be closed without raising exception


@pytest.mark.unit
class TestWebScraperUnit:
    """Additional unit tests for WebScraper."""

    def test_custom_user_agent(self):
        """Test custom user agent."""
        custom_ua = "Custom User Agent"
        scraper = WebScraper(user_agent=custom_ua)
        assert scraper.user_agent == custom_ua

    def test_session_created(self):
        """Test that session is properly created."""
        scraper = WebScraper()
        assert scraper.session is not None
        scraper.close()
