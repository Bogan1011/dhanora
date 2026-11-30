"""Conservative CPU-only transaction drafts. No model, network, or database access."""
import re
from datetime import date, timedelta
from decimal import Decimal

_PATTERN = re.compile(
    r"(?:(?P<when>today|yesterday)\s+)?(?P<verb>spent|paid|received|earned)\s+"
    r"(?:₹\s*|(?:rs\.?|inr)\s+)?(?P<amount>\d{1,10}(?:\.\d{1,2})?)\s+"
    r"(?:on|for|from)\s+(?P<note>[^\d;\n]{1,200})", re.IGNORECASE
)
_EXPENSE = {
    "groceries": "Groceries", "grocery": "Groceries", "diesel": "Fuel",
    "petrol": "Fuel", "fuel": "Fuel", "dinner": "Dining", "lunch": "Dining",
    "breakfast": "Dining", "restaurant": "Dining", "rent": "Rent",
    "electricity": "Utilities", "insurance": "Insurance", "emi": "EMI",
    "medicine": "Healthcare", "shopping": "Shopping", "subscription": "Subscriptions",
    "taxi": "Transport", "travel": "Travel",
}
_INCOME = {"salary": "Salary", "rent": "Rent", "interest": "Interest", "business": "Business"}

def parse_draft(message: str, today: date) -> dict:
    match = _PATTERN.fullmatch(message.strip())
    if not match:
        raise ValueError("Use one transaction, e.g. Spent 250 on groceries. Enter transfers and complex transactions manually.")
    fields = match.groupdict()
    note = fields["note"].strip()
    if not note or re.search(r"\b(and|then|plus|or)\b", note, re.IGNORECASE):
        raise ValueError("Enter one unambiguous transaction at a time.")
    amount = int(Decimal(fields["amount"]) * 100)
    if not 0 < amount <= 10**12:
        raise ValueError("Amount must be positive and within the supported limit.")
    kind = "expense" if fields["verb"].lower() in ("spent", "paid") else "income"
    # Exact matches only; no guessing account, transfer, or ambiguous category.
    category = (_EXPENSE if kind == "expense" else _INCOME).get(note.lower())
    return {
        "provider": "rules", "kind": kind, "amount_paise": str(amount),
        "occurred_on": (today - timedelta(days=1) if (fields["when"] or "").lower() == "yesterday" else today).isoformat(),
        "category": category, "note": note, "requires_confirmation": True,
    }
