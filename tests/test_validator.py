"""Unit tests for the data validator module."""

import pytest

from src.web_scraper.validator import DataValidator


@pytest.fixture
def validator():
    """Create a DataValidator instance for testing."""
    return DataValidator()


class TestDataValidator:
    """Test cases for DataValidator class."""

    def test_initialization(self, validator):
        """Test DataValidator initialization."""
        assert "email" in validator.valid_types
        assert "url" in validator.valid_types

    def test_validate_valid_data(self, validator):
        """Test validation of valid data."""
        data = [
            {"type": "email", "value": "test@example.com"},
            {"type": "url", "value": "https://example.com"},
        ]

        assert validator.validate(data)

    def test_validate_invalid_structure(self, validator):
        """Test validation of invalid data structure."""
        data = [{"invalid": "structure"}]
        assert not validator.validate(data)

    def test_validate_not_list(self, validator):
        """Test validation with non-list data."""
        data = {"type": "email", "value": "test@example.com"}
        assert not validator.validate(data)

    def test_validate_email_valid(self, validator):
        """Test valid email validation."""
        assert validator.validate_email("test@example.com")
        assert validator.validate_email("user.name+tag@example.co.uk")

    def test_validate_email_invalid(self, validator):
        """Test invalid email validation."""
        assert not validator.validate_email("not-an-email")
        assert not validator.validate_email("@example.com")
        assert not validator.validate_email("user@")

    def test_validate_url_valid(self, validator):
        """Test valid URL validation."""
        assert validator.validate_url("https://example.com")
        assert validator.validate_url("http://www.example.com/path")

    def test_validate_url_invalid(self, validator):
        """Test invalid URL validation."""
        assert not validator.validate_url("not-a-url")
        assert not validator.validate_url("example.com")  # Missing protocol

    def test_register_type(self, validator):
        """Test registering a new data type."""
        assert "custom" not in validator.valid_types

        validator.register_type("custom")

        assert "custom" in validator.valid_types

    def test_validate_with_custom_type(self, validator):
        """Test validation with custom registered type."""
        validator.register_type("phone")

        data = [{"type": "phone", "value": "+1-555-0123"}]

        assert validator.validate(data)


@pytest.mark.unit
class TestDataValidatorUnit:
    """Additional unit tests for DataValidator."""

    def test_validate_empty_list(self, validator):
        """Test validation of empty data list."""
        assert validator.validate([])

    def test_validate_mixed_valid_and_unknown_types(self, validator):
        """Test validation with unknown types."""
        data = [
            {"type": "email", "value": "test@example.com"},
            {"type": "unknown", "value": "some-value"},
        ]

        # Should still return True as unknown types are just logged as warnings
        assert validator.validate(data)
