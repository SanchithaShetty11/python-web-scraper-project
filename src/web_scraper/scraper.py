"""Web scraping module for fetching and retrieving web content."""

import logging
import time
from typing import Optional, Dict, Any
from urllib.parse import urljoin, urlparse

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

logger = logging.getLogger(__name__)


class WebScraper:
    """Main web scraper class for fetching web content with error handling."""

    def __init__(
        self,
        timeout: int = 10,
        retries: int = 3,
        backoff_factor: float = 0.5,
        user_agent: Optional[str] = None,
    ):
        """
        Initialize WebScraper.

        Args:
            timeout: Request timeout in seconds
            retries: Number of retries for failed requests
            backoff_factor: Backoff factor for retries
            user_agent: Custom user agent string
        """
        self.timeout = timeout
        self.retries = retries
        self.backoff_factor = backoff_factor
        self.session = self._create_session(retries, backoff_factor)
        self.user_agent = (
            user_agent
            or "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36"
        )

    def _create_session(
        self, retries: int, backoff_factor: float
    ) -> requests.Session:
        """Create a requests session with retry strategy."""
        session = requests.Session()

        retry_strategy = Retry(
            total=retries,
            backoff_factor=backoff_factor,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS"],
        )

        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)

        return session

    def fetch_url(
        self, url: str, headers: Optional[Dict[str, str]] = None
    ) -> str:
        """
        Fetch content from a URL.

        Args:
            url: URL to fetch
            headers: Optional custom headers

        Returns:
            Response content as string

        Raises:
            requests.RequestException: If request fails
        """
        try:
            if not self._is_valid_url(url):
                raise ValueError(f"Invalid URL: {url}")

            request_headers = {"User-Agent": self.user_agent}
            if headers:
                request_headers.update(headers)

            logger.info(f"Fetching URL: {url}")
            response = self.session.get(
                url, headers=request_headers, timeout=self.timeout
            )
            response.raise_for_status()

            logger.info(f"Successfully fetched {url}")
            return response.text

        except requests.RequestException as e:
            logger.error(f"Error fetching {url}: {str(e)}")
            raise

    def fetch_multiple(self, urls: list[str]) -> Dict[str, Optional[str]]:
        """
        Fetch multiple URLs.

        Args:
            urls: List of URLs to fetch

        Returns:
            Dictionary mapping URLs to content
        """
        results = {}
        for url in urls:
            try:
                results[url] = self.fetch_url(url)
            except requests.RequestException:
                results[url] = None
                time.sleep(self.backoff_factor)  # Rate limiting

        return results

    @staticmethod
    def _is_valid_url(url: str) -> bool:
        """Validate URL format."""
        try:
            result = urlparse(url)
            return all([result.scheme, result.netloc])
        except Exception:
            return False

    def close(self) -> None:
        """Close the session."""
        self.session.close()
        logger.info("Session closed")

    def __enter__(self) -> "WebScraper":
        """Context manager entry."""
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        """Context manager exit."""
        self.close()
