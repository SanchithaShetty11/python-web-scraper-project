"""Data processing pipeline for scraped content."""

import logging
import re
from typing import Any, Dict, List

import pandas as pd

logger = logging.getLogger(__name__)


class DataProcessor:
    """Process and transform scraped data."""

    def __init__(self):
        """Initialize DataProcessor."""
        self.processed_count = 0
        self.error_count = 0

    def pipeline(self, data: str) -> Dict[str, Any]:
        """
        Execute the full data processing pipeline.

        Args:
            data: Raw scraped data

        Returns:
            Processed data dictionary
        """
        try:
            logger.info("Starting data processing pipeline")

            # Clean the data
            cleaned = self.clean_text(data)

            # Extract structured data
            extracted = self.extract_data(cleaned)

            # Transform for output
            transformed = self.transform_data(extracted)

            logger.info(
                f"Pipeline complete: {self.processed_count} items processed"
            )
            return transformed

        except Exception as e:
            self.error_count += 1
            logger.error(f"Pipeline error: {str(e)}")
            raise

    def clean_text(self, text: str) -> str:
        """
        Clean and normalize text.

        Args:
            text: Raw text to clean

        Returns:
            Cleaned text
        """
        # Remove HTML tags
        text = re.sub(r"<[^>]+>", "", text)

        # Remove extra whitespace
        text = re.sub(r"\s+", " ", text)

        # Strip leading/trailing whitespace
        text = text.strip()

        self.processed_count += 1
        return text

    def extract_data(self, text: str) -> List[Dict[str, str]]:
        """
        Extract structured data from text.

        Args:
            text: Cleaned text

        Returns:
            List of extracted data dictionaries
        """
        # Example: Extract email addresses and URLs
        emails = re.findall(r"[\w\.-]+@[\w\.-]+\.\w+", text)
        urls = re.findall(r"https?://\S+", text)

        return [
            {
                "type": "email",
                "value": email,
            }
            for email in emails
        ] + [
            {
                "type": "url",
                "value": url,
            }
            for url in urls
        ]

    def transform_data(
        self, data: List[Dict[str, str]]
    ) -> Dict[str, Any]:
        """
        Transform extracted data to output format.

        Args:
            data: Extracted data

        Returns:
            Transformed data dictionary
        """
        normalized_data: List[Dict[str, str]] = []

        for item in data or []:
            if not isinstance(item, dict):
                continue

            record = dict(item)
            record_type = record.get("type")

            if not isinstance(record_type, str) or not record_type.strip():
                record["type"] = "unknown"
            else:
                record["type"] = record_type.strip()

            normalized_data.append(record)

        # Explicit columns prevent missing-column errors for empty or malformed input.
        df = pd.DataFrame(normalized_data, columns=["type", "value"])

        by_type = (
            df.groupby("type", dropna=False)
            .size()
            .to_dict()
            if not df.empty
            else {}
        )

        return {
            "count": len(normalized_data),
            "by_type": by_type,
            "raw_data": normalized_data,
            "summary": {
                "total_items": len(normalized_data),
                "unique_types": (
                    df["type"].drop_duplicates().tolist()
                    if not df.empty
                    else []
                ),
            },
        }

    def reset_counters(self) -> None:
        """Reset processing counters."""
        self.processed_count = 0
        self.error_count = 0
