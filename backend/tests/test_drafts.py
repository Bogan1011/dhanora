from datetime import date
import pytest
from app.drafts import parse_draft

def test_cpu_draft_exact_amount_and_date():
    d = parse_draft("Yesterday spent 250.05 on diesel", date(2026, 11, 30))
    assert d == {"provider": "rules", "kind": "expense", "amount_paise": "25005",
                 "occurred_on": "2026-11-29", "category": "Fuel", "note": "diesel",
                 "requires_confirmation": True}

def test_income_and_unknown_category():
    assert parse_draft("Received 50000 from salary", date(2026, 11, 30))["kind"] == "income"
    assert parse_draft("Spent 100 on stationery", date(2026, 11, 30))["category"] is None

@pytest.mark.parametrize("message", [
    "Spent 0 on fuel", "Spent 1.999 on fuel", "Spent 200 on fuel and 100 on lunch",
    "Transfer 100 to cash", "Spent -100 on food", "Spent 100 on fuel and lunch",
    "Spent 100 on fuel; paid lunch", "Spent 10000000001 on fuel",
])
def test_reject_unsupported_or_ambiguous(message):
    with pytest.raises(ValueError):
        parse_draft(message, date(2026, 11, 30))
