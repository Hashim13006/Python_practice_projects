import json
import pytest
from expense_tracker import load, save, add_item, remove_item, total, main


# --- Unit Tests: Storage (load & save) ---

def test_load_nonexistent_file(tmp_path):
    file_path = tmp_path / "missing.json"
    assert load(file_path) == []


def test_load_empty_or_whitespace_file(tmp_path):
    file_path = tmp_path / "empty.json"
    file_path.write_text("   \n\t  ", encoding="utf-8")
    assert load(file_path) == []


def test_load_invalid_json(tmp_path):
    file_path = tmp_path / "bad.json"
    file_path.write_text("{not valid json", encoding="utf-8")
    with pytest.raises(ValueError, match="does not contain valid JSON"):
        load(file_path)


def test_load_non_list_json(tmp_path):
    file_path = tmp_path / "dict.json"
    file_path.write_text('{"id": 1, "description": "Coffee", "amount": 5.0}', encoding="utf-8")
    with pytest.raises(ValueError, match="must contain a list of expenses"):
        load(file_path)


def test_save_and_load_roundtrip(tmp_path):
    file_path = tmp_path / "expenses.json"
    sample_data = [{"id": 1, "description": "Lunch", "amount": 12.5}]
    save(file_path, sample_data)
    assert load(file_path) == sample_data


# --- Unit Tests: Core Logic ---

def test_add_item_success():
    items = []
    item1 = add_item(items, "  Coffee  ", 4.5)
    assert item1 == {"id": 1, "description": "Coffee", "amount": 4.5}
    assert len(items) == 1

    # Verify auto-incrementing ID
    item2 = add_item(items, "Sandwich", 10)
    assert item2["id"] == 2
    assert isinstance(item2["amount"], float)


def test_add_item_after_deletion_keeps_incrementing():
    items = [
        {"id": 1, "description": "A", "amount": 5.0},
        {"id": 5, "description": "B", "amount": 10.0},
    ]
    new_item = add_item(items, "C", 15.0)
    assert new_item["id"] == 6


@pytest.mark.parametrize("bad_desc", ["", "   ", "\n\t"])
def test_add_item_empty_description(bad_desc):
    with pytest.raises(ValueError, match="Description cannot be empty"):
        add_item([], bad_desc, 10.0)


@pytest.mark.parametrize("bad_amount", [0, -1, -0.01])
def test_add_item_invalid_amount(bad_amount):
    with pytest.raises(ValueError, match="Amount must be greater than 0"):
        add_item([], "Valid description", bad_amount)


def test_remove_item_success():
    items = [
        {"id": 1, "description": "Coffee", "amount": 3.5},
        {"id": 2, "description": "Book", "amount": 15.0},
    ]
    remove_item(items, 1)
    assert len(items) == 1
    assert items[0]["id"] == 2


def test_remove_item_not_found():
    items = [{"id": 1, "description": "Coffee", "amount": 3.5}]
    with pytest.raises(ValueError, match="No expense with id 99"):
        remove_item(items, 99)


def test_total():
    assert total([]) == 0.0
    items = [
        {"id": 1, "description": "A", "amount": 10.25},
        {"id": 2, "description": "B", "amount": 4.75},
    ]
    assert total(items) == 15.0


# --- Integration Tests: CLI (main) ---

def test_cli_full_workflow(tmp_path, capsys):
    db_file = str(tmp_path / "cli_expenses.json")

    # 1. List when empty
    assert main(["--file", db_file, "list"]) == 0
    assert "No expenses yet." in capsys.readouterr().out

    # 2. Add two expenses
    assert main(["--file", db_file, "add", "Groceries", "45.5"]) == 0
    assert "Added #1: Groceries (45.50)" in capsys.readouterr().out

    assert main(["--file", db_file, "add", "Internet", "60"]) == 0
    assert "Added #2: Internet (60.00)" in capsys.readouterr().out

    # 3. List populated expenses
    assert main(["--file", db_file, "list"]) == 0
    out = capsys.readouterr().out
    assert "1: Groceries - 45.50" in out
    assert "2: Internet - 60.00" in out

    # 4. Check total
    assert main(["--file", db_file, "total"]) == 0
    assert "Total: 105.50" in capsys.readouterr().out

    # 5. Remove an expense
    assert main(["--file", db_file, "remove", "1"]) == 0
    assert "Removed #1" in capsys.readouterr().out

    # 6. Verify updated total
    assert main(["--file", db_file, "total"]) == 0
    assert "Total: 60.00" in capsys.readouterr().out


def test_cli_error_handling_writes_to_stderr(tmp_path, capsys):
    db_file = str(tmp_path / "cli_errors.json")

    # Attempt to add a negative amount
    exit_code = main(["--file", db_file, "add", "Bad item", "-5"])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert captured.out == ""
    assert "Error: Amount must be greater than 0" in captured.err
