import argparse
import json
import sys
from pathlib import Path


def load(path: Path) -> list[dict]:
    if not path.exists():
        return []

    text = path.read_text(encoding="utf-8")

    if not text.strip():
        return []

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError(f"{path} does not contain valid JSON")

    if not isinstance(data, list):
        raise ValueError(f"{path} must contain a list of expenses")

    return data


def save(path: Path, items: list[dict]) -> None:
    text = json.dumps(items, indent=2)
    path.write_text(text, encoding="utf-8")


def add_item(items: list[dict], description: str, amount: float) -> dict:
    description = description.strip()
    if not description:
        raise ValueError("Description cannot be empty")
    if amount <= 0:
        raise ValueError("Amount must be greater than 0")

    if items:
        new_id = max(item["id"] for item in items) + 1
    else:
        new_id = 1

    item = {"id": new_id, "description": description, "amount": float(amount)}
    items.append(item)
    return item


def remove_item(items: list[dict], item_id: int) -> None:
    for item in items:
        if item["id"] == item_id:
            items.remove(item)
            return
    # Unindented so this only runs AFTER the entire loop finishes without finding a match
    raise ValueError(f"No expense with id {item_id}")


def total(items: list[dict]) -> float:
    return float(sum(item["amount"] for item in items))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Track expenses in a JSON file")
    parser.add_argument("--file", default="expenses.json", help="data file to use")
    sub = parser.add_subparsers(dest="command", required=True)

    add_cmd = sub.add_parser("add", help="add an expense")
    add_cmd.add_argument("description")
    add_cmd.add_argument("amount", type=float)

    sub.add_parser("list", help="show all expenses")

    remove_cmd = sub.add_parser("remove", help="remove an expense by id")
    remove_cmd.add_argument("id", type=int)

    sub.add_parser("total", help="show the total")

    args = parser.parse_args(argv)
    path = Path(args.file)

    try:
        items = load(path)
        if args.command == "add":
            item = add_item(items, args.description, args.amount)
            save(path, items)
            print(f"Added #{item['id']}: {item['description']} ({item['amount']:.2f})")
        elif args.command == "list":
            if not items:
                print("No expenses yet.")
            for item in items:
                print(f"{item['id']}: {item['description']} - {item['amount']:.2f}")
        elif args.command == "remove":
            remove_item(items, args.id)
            save(path, items)
            print(f"Removed #{args.id}")
        elif args.command == "total":
            print(f"Total: {total(items):.2f}")
    except ValueError as error:
        # Print errors to sys.stderr (standard practice for CLI tools)
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
