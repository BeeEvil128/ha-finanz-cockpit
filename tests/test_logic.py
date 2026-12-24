"""Test the calculations."""

from datetime import date

import pytest

from custom_components.finanz_cockpit import logic


def empty() -> dict:
    budgets = {
        "food": {"id": "food", "name": "Lebensmittel", "hint": "", "amount": 500.0},
        "fuel": {"id": "fuel", "name": "Tanken", "hint": "", "amount": 100.0},
    }
    return {
        "fixed": {},
        "budgets": budgets,
        "transactions": {},
        "receipts": {},
        "rules": {},
        "dismissed": [],
    }


def fixed(
    key: str, amount: float, rhythm="monthly", month=1, day=1, kind="expense", match=""
) -> dict:
    return {
        "id": key,
        "name": key,
        "kind": kind,
        "amount": amount,
        "rhythm": rhythm,
        "month": month,
        "day": day,
        "match": match,
        "paid": [],
    }


def row(day: str, amount: float, name: str, text: str = "", **extra) -> dict:
    return {
        "date": day,
        "amount": amount,
        "counterparty": name,
        "description": text,
        "status": "BOOK",
        "currency": "EUR",
        **extra,
    }


def receipt(key: str, day: str, total: float, items: list) -> dict:
    return {
        "id": key,
        "date": day,
        "store": "REWE",
        "total": total,
        "files": [],
        "transaction": None,
        "items": [{"name": n, "amount": a, "budget": b} for n, a, b in items],
    }


@pytest.mark.parametrize(
    ("raw", "expected"),
    [("1.234,56 €", 1234.56), ("1,234.56", 1234.56), ("12,5", 12.5), (3, 3.0), ("x", 0), (None, 0)],
)
def test_to_amount(raw, expected) -> None:
    assert logic.to_amount(raw) == expected


def test_nan_is_no_amount() -> None:
    assert logic.to_amount(float("nan")) == 0
    assert logic.to_amount(float("inf")) == 0


def test_redact_removes_account_numbers() -> None:
    text = logic.redact(
        "REWE DE12 3456 7890 1234 5678 90 DE12345678901234567890 Ref 123456789 Nr 42"
    )
    assert "3456" not in text
    assert "123456" not in text
    assert text.startswith("REWE")
    assert text.endswith("Nr 42")


def test_paypal_shops_are_separate_merchants() -> None:
    one = logic.merchant_key("PayPal Europe S.a.r.l.", "123 Ihr Einkauf bei Spotify AB")
    two = logic.merchant_key("PayPal Europe S.a.r.l.", "124 Ihr Einkauf bei Lieferando")
    assert one != two
    assert logic.merchant_key("REWE Markt 0815") == logic.merchant_key("REWE Markt 4711")


def test_short_months() -> None:
    item = fixed("Miete", 900, day=31)
    assert logic.due_dates(item, date(2026, 2, 1), date(2026, 2, 28)) == [date(2026, 2, 28)]


def test_payment_before_month_end_counts_for_next_month() -> None:
    assert logic.period_for(fixed("Miete", 900, day=1), date(2026, 11, 30)) == "2026-12-01"
    assert logic.period_for(fixed("Miete", 900, day=1), date(2026, 12, 3)) == "2026-12-01"
    yearly = fixed("Kfz", 600, "yearly", month=1, day=1)
    assert logic.period_for(yearly, date(2026, 12, 29)) == "2027-01-01"
    assert logic.period_for(yearly, date(2026, 7, 1)) is None


def test_import_skips_known_keeps_twins() -> None:
    data = empty()
    rows = [row("2026-12-01", -5, "Bäcker"), row("2026-12-01", -5, "Bäcker")]
    assert logic.import_transactions(data, "a", rows, "EUR") == 2
    assert logic.import_transactions(data, "a", rows, "EUR") == 0
    pending = row("2026-12-02", -7, "X", status="PDNG")
    assert logic.import_transactions(data, "a", [pending], "EUR") == 0


def test_entry_reference_survives_changed_text() -> None:
    data = empty()
    logic.import_transactions(
        data, "a", [row("2026-12-01", -5, "A", raw={"entry_reference": "r1"})], "EUR"
    )
    again = [row("2026-12-01", -5, "A", "new text", raw={"entry_reference": "r1"})]
    assert logic.import_transactions(data, "a", again, "EUR") == 0


def test_purchase_date_from_text() -> None:
    booked = date(2026, 12, 4)
    assert logic.purchase_date("2026-12-01T18:22 Debitk.", booked) == date(2026, 12, 1)
    assert logic.purchase_date("DATUM 02.12.2026 Karte", booked) == date(2026, 12, 2)
    assert logic.purchase_date("2020-01-01T10:00", booked) == booked


def test_classify_fixed_transfer_and_rule() -> None:
    data = empty()
    data["fixed"]["strom"] = fixed("strom", 100, match="stadtwerke, swk")
    data["rules"]["rewe"] = "food"
    logic.import_transactions(
        data,
        "a",
        [
            row("2026-12-01", -105, "Stadtwerke Musterstadt"),
            row("2026-12-01", -300, "Stadtwerke Musterstadt"),
            row("2026-12-02", -200, "Sparen"),
            row("2026-12-03", -20, "REWE"),
        ],
        "EUR",
    )
    logic.import_transactions(data, "b", [row("2026-12-03", 200, "Ich")], "EUR")
    logic.classify(data)
    status = {(t["amount"], t["account"]): t["status"] for t in data["transactions"].values()}
    assert status[(-105.0, "a")] == "fixed"
    assert status[(-300.0, "a")] == "open"
    assert status[(-200.0, "a")] == status[(200.0, "b")] == "transfer"
    assert status[(-20.0, "a")] == "budget"
    assert "2026-12-01" in logic.paid_periods(data)["strom"]


def test_receipt_replaces_card_payment_once() -> None:
    data = empty()
    data["rules"]["rewe"] = "food"
    rows = [row("2026-12-03", -30, "REWE"), row("2026-12-04", -30, "REWE")]
    logic.import_transactions(data, "a", rows, "EUR")
    data["receipts"]["r"] = receipt(
        "r", "2026-12-03", 30, [("Brot", 20, "food"), ("Diesel", 8, "fuel")]
    )
    logic.classify(data)
    logic.link_receipts(data)
    linked = [t for t in data["transactions"].values() if t["receipt"]]
    assert [t["date"] for t in linked] == ["2026-12-03"]
    # Receipt: 20 + 8 + 2 unexplained. Second payment: 30 through the rule.
    assert logic.spending(data, "2026-12") == {"food": 50, "fuel": 8, None: 2}


def test_summary_counts_overspent_budget_and_reserve() -> None:
    data = empty()
    data["fixed"] = {
        "lohn": fixed("lohn", 3000, kind="income"),
        "miete": fixed("miete", 1000, day=28),
        "kfz": fixed("kfz", 600, "yearly", month=3),
    }
    data["receipts"]["r"] = receipt("r", "2026-12-03", 150, [("Diesel", 150, "fuel")])
    result = logic.summarize(data, date(2026, 12, 20))
    assert result["reserve"] == 50
    # 3000 - 1000 - 50 - 500 food - 150 fuel (more than its 100)
    assert result["free"] == 1300
    assert result["yearly"] == 12600
    assert [(u["id"], u["due"]) for u in result["upcoming"]] == [("miete", "2026-12-28")]
    assert result["history"][-1] == {"month": "2026-12", "spent": 150}


def test_suggestions_need_two_regular_months() -> None:
    data = empty()
    rows = [
        row("2026-10-05", -29.9, "McFIT"),
        row("2026-11-05", -29.9, "McFIT"),
        row("2026-10-06", -20, "REWE"),
        row("2026-11-06", -90, "REWE"),
        row("2026-10-28", 2500, "Arbeitgeber GmbH"),
        row("2026-11-28", 2600, "Arbeitgeber GmbH"),
    ]
    logic.import_transactions(data, "a", rows, "EUR")
    found = logic.suggestions(data)
    assert [(s["kind"], s["name"]) for s in found] == [
        ("income", "Arbeitgeber GmbH"),
        ("expense", "McFIT"),
    ]
    data["dismissed"].append(found[1]["key"])
    assert len(logic.suggestions(data)) == 1


def test_build_receipt_cleans_ai_answer() -> None:
    today = date(2026, 12, 24)
    answer = logic.extract_json(
        '```json\n{"readable":true,"store":"REWE","date":null,"total":"3,28",'
        '"items":[{"name":"Milch","amount":"1,29","budget":"lebensmittel"},'
        '{"name":"X","amount":1.99,"budget":"Erfunden"},"quatsch"]}\n```'
    )
    result = logic.build_receipt(answer, empty()["budgets"], today)
    assert result["date"] == "2026-12-24"
    assert result["date_guessed"] is True
    assert result["total"] == 3.28
    assert [i["budget"] for i in result["items"]] == ["food", None]
    assert logic.build_receipt({"readable": False}, {}, today) is None
    assert logic.build_receipt([], {}, today) is None


def _paypal(purchases: list, debits: list) -> dict:
    data = empty()
    logic.import_transactions(data, "pp", purchases, "EUR")
    logic.import_transactions(data, "bank", debits, "EUR")
    return data


def test_paypal_purchase_counts_once() -> None:
    debit = "PayPal Europe S.a.r.l."
    data = _paypal(
        [row("2026-12-01", -25, "Shop A"), row("2026-12-01", -9, "Shop B")],
        [
            row("2026-12-04", -25, debit),
            row("2026-12-05", -25, debit),  # no purchase left: stays visible
            row("2026-12-20", -9, debit),  # too late
            row("2026-12-02", -25, "Baumarkt"),  # same amount, not PayPal
        ],
    )
    for _ in range(2):  # running again must not use a purchase twice
        logic.classify(data, frozenset({"pp"}))
        found = [t["date"] for t in data["transactions"].values() if t["status"] == "transfer"]
        assert found == ["2026-12-04"]
    assert logic.spending(data, "2026-12") == {None: 25 + 9 + 25 + 9 + 25}


def test_paypal_debit_counts_without_paypal_account() -> None:
    data = _paypal([], [row("2026-12-04", -25, "PayPal Europe")])
    logic.classify(data)
    assert logic.spending(data, "2026-12") == {None: 25}


def test_paypal_fixed_cost_moves_to_the_purchase() -> None:
    data = _paypal(
        [row("2026-12-01", -13, "NF Intl")],
        [row("2026-12-03", -13, "PayPal", "Einkauf bei Netflix")],
    )
    data["fixed"]["n"] = fixed("n", 13, match="netflix")
    logic.classify(data, frozenset({"pp"}))
    assert {t["account"]: t["status"] for t in data["transactions"].values()} == {
        "pp": "fixed",
        "bank": "transfer",
    }
    assert "2026-12-01" in logic.paid_periods(data)["n"]


def test_question_marks_from_the_bank_are_removed() -> None:
    data = empty()
    rows = [row("2026-12-06", -9.99, "Tesla?DE?Subscription")]
    assert logic.import_transactions(data, "a", rows, "EUR") == 1
    assert logic.import_transactions(data, "a", rows, "EUR") == 0
    # A search word saved before the names were cleaned still fits.
    data["fixed"]["t"] = fixed("t", 9.99, match="tesla?de?subscription")
    logic.classify(data)
    booking = next(iter(data["transactions"].values()))
    assert (booking["name"], booking["status"]) == ("Tesla DE Subscription", "fixed")
