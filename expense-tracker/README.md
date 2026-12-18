# CLI Expense Tracker

A lightweight command-line interface (CLI) tool written in Python to track personal expenses and store them locally in a JSON file.

## Features

* **Add expenses** with automatic ID generation and input validation.
* **List all recorded expenses** formatted cleanly to two decimal places.
* **Remove expenses** by their unique ID.
* **Calculate total spending** across all saved items.
* **Custom storage path** support via `--file` (defaults to `expenses.json`).

## Requirements

* Python 3.10+ (uses standard library modules only: `argparse`, `json`, `sys`, `pathlib`)
* `pytest` (optional, for running the test suite)

## Usage

Run the script using Python and pass one of the available subcommands (`add`, `list`, `remove`, or `total`).

### Add an expense
```bash
python expense_tracker.py add "Coffee" 4.50
# Output: Added #1: Coffee (4.50)
```

### List all expenses
```bash
python expense_tracker.py list
# Output:
# 1: Coffee - 4.50
```

### View total expenses
```bash
python expense_tracker.py total
# Output: Total: 4.50
```

### Remove an expense by ID
```bash
python expense_tracker.py remove 1
# Output: Removed #1
```

### Use a custom JSON file
By default, data is saved to `expenses.json` in the current directory. You can specify a different file using the `--file` flag before the subcommand:
```bash
python expense_tracker.py --file work_expenses.json add "Taxi" 22.00
python expense_tracker.py --file work_expenses.json list
```

## Running Tests

Make sure `pytest` is installed:
```bash
pip install pytest
```

Run the test suite from the project root:
```bash
pytest -v
```
