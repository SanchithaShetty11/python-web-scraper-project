"""Data validation module for scraped content."""

import logging
from typing import Any, Dict, List

logger = logging.getLogger(__name__)


class DataValidator:
    """Validate scraped data against defined schemas."""

    def __init__(self):
        """Initialize DataValidator."""
        self.valid_types = {"email", "url", "text", "number"}

    def validate(self, data: List[Dict[str, str]]) -> bool:
        """
        Validate data structure and content.

        Args:
            data: Data to validate

        Returns:
            True if valid, False otherwise
        """
        try:
            if not isinstance(data, list):
                logger.error("Data must be a list")
                return False

            for item in data:
                if not isinstance(item, dict):
                    logger.error("Each item must be a dictionary")
                    return False

                if "type" not in item or "value" not in item:
                    logger.error("Each item must have 'type' and 'value'")
                    return False

                if item["type"] not in self.valid_types:
                    logger.warning(f"Unknown type: {item['type']}")

            logger.info(f"Validation successful for {len(data)} items")
            return True

        except Exception as e:
            logger.error(f"Validation error: {str(e)}")
            return False

    def validate_email(self, email: str) -> bool:
        """
        Validate email format.

        Args:
            email: Email to validate

        Returns:
            True if valid email format
        """
        import re

        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, email))

    def validate_url(self, url: str) -> bool:
        """
        Validate URL format.

        Args:
            url: URL to validate

        Returns:
            True if valid URL format
        """
        import re

        pattern = (
            r"^https?://(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\."
            r"[a-zA-Z0-9()]{1,6}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&/=]*)$"
        )
        return bool(re.match(pattern, url))

    def register_type(self, type_name: str) -> None:
        """
        Register a new valid data type.

        Args:
            type_name: Name of the type to register
        """
        self.valid_types.add(type_name)
        logger.info(f"Registered new type: {type_name}")
