# Test Automation Scenario 1

Python Selenium WebDriver and Pytest automation project.

## Technologies

- Python
- Selenium WebDriver
- Pytest
- Google Chrome
- PyCharm

## Test Scenarios

1. Basic Web Page
2. Element Attributes
3. Locator Approaches
4. Find By Playground
5. HTML Tag Examples
6. JavaScript Alerts

Additional scenarios will be implemented progressively.

## Project Structure

- tests/ - Automated tests
- conftest.py - Shared Pytest fixtures
- pytest.ini - Pytest configuration
- requirements.txt - Python dependencies

## Installation

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Running Tests

Run all tests:

```powershell
python -m pytest tests/ -v
```

Run a specific test module:

```powershell
python -m pytest tests/test_locators.py -v
```

## Author

Mateusz Janecki