"""Utility functions for the web scraper package."""

import logging
import os
from typing import Optional

from dotenv import load_dotenv


def setup_logging(
    log_level: Optional[str] = None, log_file: Optional[str] = None
) -> None:
    """
    Set up logging configuration.

    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Optional log file path
    """
    # Load from environment if not provided
    if log_level is None:
        log_level = os.getenv("LOG_LEVEL", "INFO")

    if log_file is None:
        log_file = os.getenv("LOG_FILE", None)

    # Configure logging
    log_format = (
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    handlers = [
        logging.StreamHandler(),  # Console output
    ]

    if log_file:
        handlers.append(logging.FileHandler(log_file))

    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format=log_format,
        handlers=handlers,
    )

    logger = logging.getLogger(__name__)
    logger.info(f"Logging configured at {log_level} level")


def load_config() -> None:
    """Load environment variables from .env file."""
    load_dotenv()


def get_env(key: str, default: Optional[str] = None) -> str:
    """
    Get environment variable with optional default.

    Args:
        key: Environment variable name
        default: Default value if not found

    Returns:
        Environment variable value or default
    """
    return os.getenv(key, default or "")


def retry_on_exception(
    max_attempts: int = 3, delay: float = 1.0
) -> callable:
    """
    Decorator to retry a function on exception.

    Args:
        max_attempts: Maximum number of attempts
        delay: Delay between attempts in seconds

    Returns:
        Decorated function
    """
    import time
    from functools import wraps

    def decorator(func: callable) -> callable:
        @wraps(func)
        def wrapper(*args: any, **kwargs: any) -> any:
            last_exception = None

            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        time.sleep(delay)

            raise last_exception

        return wrapper

    return decorator
