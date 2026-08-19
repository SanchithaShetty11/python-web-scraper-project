"""Web Scraper Package

A modular web scraping application with data processing pipeline.
"""

__version__ = "1.0.0"
__author__ = "Your Name"

from .scraper import WebScraper
from .processor import DataProcessor
from .validator import DataValidator
from .utils import setup_logging

__all__ = [
    "WebScraper",
    "DataProcessor",
    "DataValidator",
    "setup_logging",
]
