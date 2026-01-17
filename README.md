# Fortune Cookie CLI App

A simple command-line application for opening fortune cookies with an interactive menu.

## Features

- Open single or multiple fortune cookies
- Track how many cookies you've opened
- Beautiful ASCII art display
- 200+ unique fortune messages

## Installation

No external dependencies required! The app uses only Python standard library.

For running tests, install pytest:

```bash
pip install -r requirements.txt
```

## Usage

Run the app:

```bash
python fortune_cookie.py
```

Or make it executable and run directly:

```bash
chmod +x fortune_cookie.py
./fortune_cookie.py
```

## Running Tests

To run the test suite:

```bash
pytest test_fortune_cookie.py -v
```

Or run all tests:

```bash
pytest
```

The test suite includes:
- Tests for all core functions
- Input validation tests
- Edge case handling
- Mocking for user input/output

## Test Coverage

The test suite covers:
- `open_fortune_cookie()` - Random fortune selection
- `display_fortune()` - Fortune display formatting
- `print_menu()` - Menu display
- `print_fortune_cookie()` - ASCII art display
- `show_cookie_count()` - Count display
- `open_single_cookie()` - Single cookie opening flow
- `open_multiple_cookies()` - Multiple cookie opening with validation
- `exit_app()` - Exit functionality
- Fortune list validation

## Project Structure

```
.
├── fortune_cookie.py      # Main application
├── test_fortune_cookie.py # Test suite
├── requirements.txt       # Python dependencies
├── pytest.ini            # Pytest configuration
└── README.md             # This file
```
