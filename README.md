# Python Web Scraper Project

A modular, production-ready web scraping application with data processing pipeline and comprehensive test suite.

## Features

- **Modular Architecture**: Separated concerns with scraper, processor, and utilities modules
- **Data Processing Pipeline**: Validate, clean, and transform scraped data
- **Error Handling**: Robust error handling and logging
- **Type Hints**: Full type annotations for better code quality
- **Test Suite**: Comprehensive unit and integration tests with pytest
- **Environment Configuration**: Support for environment variables

## Project Structure

```
python_web_scraper_project/
├── src/
│   └── web_scraper/
│       ├── __init__.py
│       ├── scraper.py              # Core web scraping logic
│       ├── processor.py             # Data processing pipeline
│       ├── validator.py             # Data validation
│       └── utils.py                 # Utility functions
├── tests/
│   ├── __init__.py
│   ├── test_scraper.py
│   ├── test_processor.py
│   ├── test_validator.py
│   └── test_integration.py
├── examples/
│   └── basic_scrape.py             # Example usage
├── .env.example                     # Environment variables template
├── requirements.txt                 # Python dependencies
├── pytest.ini                       # Pytest configuration
└── README.md                        # This file
```

## Installation

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   ```bash
   cp .env.example .env
   ```

## Usage

### Basic Example

```python
from web_scraper.scraper import WebScraper
from web_scraper.processor import DataProcessor

# Initialize scraper
scraper = WebScraper(timeout=10)

# Scrape data
raw_data = scraper.fetch_url("https://example.com")

# Process data
processor = DataProcessor()
cleaned_data = processor.pipeline(raw_data)

print(cleaned_data)
```

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src/web_scraper

# Run specific test file
pytest tests/test_scraper.py
```

## Configuration

### Environment Variables

Create a `.env` file based on `.env.example`:

```
REQUEST_TIMEOUT=10
RETRY_ATTEMPTS=3
LOG_LEVEL=INFO
```

## Module Documentation

### `scraper.py`
Handles HTTP requests, error handling, and data fetching.

### `processor.py`
Implements the data processing pipeline with cleaning and transformation.

### `validator.py`
Validates scraped data against defined schemas.

### `utils.py`
Common utilities like logging setup and helpers.

## Testing

The project includes comprehensive tests:
- **Unit tests**: Test individual modules in isolation
- **Integration tests**: Test module interactions
- **Fixtures**: Reusable test data and mocks

Run tests with:
```bash
pytest -v
```

## Code Quality

Format code with Black:
```bash
black src/ tests/
```

Check style with Flake8:
```bash
flake8 src/ tests/
```

## License

MIT License - see LICENSE file for details
