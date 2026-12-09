import json
from datetime import datetime
from pathlib import Path

DATA_FILE = Path("expenses.json")


def load_expenses() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_expenses(expenses: list[dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)


def add_expense(amount: float, category: str, note: str = "") -> dict:
    expenses = load_expenses()
    item = {
        "id": len(expenses) + 1,
        "amount": round(amount, 2),
        "category": category.strip().capitalize(),
        "note": note.strip(),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    expenses.append(item)
    save_expenses(expenses)
    return item


def get_total(expenses: list[dict]) -> float:
    return round(sum(item["amount"] for item in expenses), 2)


def get_by_category(expenses: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = round(totals.get(cat, 0.0) + item["amount"], 2)
        return totals