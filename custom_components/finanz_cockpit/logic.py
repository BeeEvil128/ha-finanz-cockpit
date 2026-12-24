"""Pure calculations of Finanz-Cockpit. No Home Assistant imports, so easy to test."""

from __future__ import annotations

import calendar
from datetime import date, timedelta
import hashlib
import json
import re
from statistics import median
from typing import Any

RHYTHMS = {"monthly": 1, "quarterly": 3, "halfyearly": 6, "yearly": 12}
AMOUNT_TOLERANCE = 0.15
RECEIPT_MAX_DAYS = 3
PAYPAL_MAX_DAYS = 7

_IBAN = re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){2,7}(?:\s?[A-Z0-9]{1,4})?\b")
_LONG_NUMBER = re.compile(r"\d{6,}")
_PAYPAL = re.compile(r"(?:einkauf bei|purchase at|bei)\s+(.+)", re.IGNORECASE)


# --- small helpers -----------------------------------------------------------


def parse_date(value: Any) -> date | None:
    """Return a date from an ISO string, or None."""
    try:
        return date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def to_amount(value: Any) -> float:
    """Read a number the way people and language models write it."""
    if isinstance(value, bool) or value is None:
        return 0.0
    if isinstance(value, int | float):
        number = float(value)
    else:
        text = re.sub(r"[^\d,.\-]", "", str(value))
        if "," in text and text.rfind(",") > text.rfind("."):
            text = text.replace(".", "").replace(",", ".")
        else:
            text = text.replace(",", "")
        try:
            number = float(text)
        except ValueError:
            return 0.0
    if number != number or abs(number) > 1e9:  # NaN, infinity or nonsense
        return 0.0
    return round(number, 2)


def redact(text: str) -> str:
    """Remove account numbers and other long numbers before text leaves the house."""
    return _LONG_NUMBER.sub("#", _IBAN.sub("#", text))


def clean_name(name: str) -> str:
    """Make names readable: some banks send ? where a space or umlaut was."""
    return " ".join(re.sub(r"\?+", " ", name).split())


def merchant_key(name: str, text: str = "") -> str:
    """Return a stable key for a merchant, without branch numbers and punctuation."""
    source = name or text
    if "paypal" in name.lower():
        found = _PAYPAL.search(text)
        # Never learn a rule for PayPal as a whole: every shop would land in it.
        source = found.group(1) if found else f"paypal {text}"
    words = re.sub(r"[^a-zäöüßéèáà& ]+", " ", source.lower()).split()
    return " ".join(words[:3])


def purchase_date(text: str, booked: date) -> date:
    """Find the day of the card payment in the text; banks often book days later."""
    candidates: list[date] = []
    for year, month, day in re.findall(r"(20\d{2})-(\d{2})-(\d{2})T\d{2}:\d{2}", text):
        candidates.append(_safe_date(int(year), int(month), int(day)))
    for day, month, year in re.findall(r"DATUM (\d{2})\.(\d{2})\.(20\d{2})", text):
        candidates.append(_safe_date(int(year), int(month), int(day)))
    for found in candidates:
        if 0 <= (booked - found).days <= 10:
            return found
    return booked


def _safe_date(year: int, month: int, day: int) -> date:
    try:
        return date(year, month, day)
    except ValueError:
        return date.min


def _on_day(year: int, month: int, day: int) -> date:
    return date(year, month, min(day, calendar.monthrange(year, month)[1]))


def _shift(year: int, month: int, by: int) -> tuple[int, int]:
    index = year * 12 + month - 1 + by
    return index // 12, index % 12 + 1


# --- fixed costs and income --------------------------------------------------


def is_due_in(item: dict[str, Any], month: int) -> bool:
    """Tell if a fixed item is due in this month of the year."""
    return (month - item.get("month", 1)) % RHYTHMS[item["rhythm"]] == 0


def due_dates(item: dict[str, Any], start: date, end: date) -> list[date]:
    """Return every due date from start to end, both included."""
    result = []
    year, month = start.year, start.month
    while (year, month) <= (end.year, end.month):
        if is_due_in(item, month):
            due = _on_day(year, month, item["day"])
            if start <= due <= end:
                result.append(due)
        year, month = _shift(year, month, 1)
    return result


def period_for(item: dict[str, Any], paid_on: date) -> str | None:
    """Return the due date (ISO) a payment belongs to.

    A rent for December is often paid at the end of November, so the nearest due
    date counts and not the calendar month.
    """
    reach = 16 if item["rhythm"] == "monthly" else 45
    dues = due_dates(item, paid_on - timedelta(days=reach), paid_on + timedelta(days=reach))
    if not dues:
        return None
    return min(dues, key=lambda due: abs((due - paid_on).days)).isoformat()


def paid_periods(data: dict[str, Any]) -> dict[str, set[str]]:
    """Return the settled due dates per fixed item."""
    result = {key: set(item.get("paid", [])) for key, item in data["fixed"].items()}
    for booking in data["transactions"].values():
        if booking["status"] == "fixed" and booking["ref"] in result:
            booked = parse_date(booking["date"])
            period = period_for(data["fixed"][booking["ref"]], booked) if booked else None
            if period:
                result[booking["ref"]].add(period)
    return result


# --- transactions ------------------------------------------------------------


def import_transactions(
    data: dict[str, Any], account: str, rows: list[dict[str, Any]], currency: str
) -> int:
    """Add booked transactions of one account. Known ones are skipped."""
    seen: dict[str, int] = {}
    added = 0
    for row in rows:
        booked = parse_date(row.get("date"))
        if row.get("status") not in (None, "BOOK") or booked is None or row.get("amount") is None:
            continue
        if (row.get("currency") or currency) != currency:
            continue
        amount = to_amount(row["amount"])
        if not amount:
            continue
        name = str(row.get("counterparty") or "").strip()[:80]  # raw: part of the key
        text = str(row.get("description") or "").strip()[:240]
        raw = row.get("raw") if isinstance(row.get("raw"), dict) else {}
        base = raw.get("entry_reference") or f"{booked}|{amount}|{name}|{text}"
        seen[base] = seen.get(base, 0) + 1
        key = hashlib.sha256(f"{account}|{base}|{seen[base]}".encode()).hexdigest()[:20]
        if key in data["transactions"]:
            continue
        data["transactions"][key] = {
            "id": key,
            "account": account,
            "date": purchase_date(text, booked).isoformat(),
            "amount": amount,
            "name": clean_name(name),
            "text": text,
            "status": "open" if amount < 0 else "income",
            "ref": None,
            "manual": False,
            "receipt": None,
        }
        added += 1
    return added


def matches_fixed(item: dict[str, Any], booking: dict[str, Any]) -> bool:
    """Tell if a booking pays this fixed item (or is this income)."""
    if (booking["amount"] > 0) != (item["kind"] == "income"):
        return False
    if abs(abs(booking["amount"]) - item["amount"]) > item["amount"] * AMOUNT_TOLERANCE + 0.005:
        return False
    haystack = clean_name(f"{booking['name']} {booking['text']}").lower()
    terms = [clean_name(term).lower() for term in (item.get("match") or item["name"]).split(",")]
    return any(len(term) >= 3 and term in haystack for term in terms)


def classify(data: dict[str, Any], paypal: frozenset[str] = frozenset()) -> None:
    """Assign everything that is certain: fixed items, own transfers, learned rules.

    paypal holds the accounts that are PayPal accounts.
    """
    pending = sorted(
        (
            t
            for t in data["transactions"].values()
            if not t["manual"] and t["status"] in ("open", "income")
        ),
        key=lambda t: (t["date"], t["id"]),
    )
    for booking in pending:
        found = [f for f in data["fixed"].values() if matches_fixed(f, booking)]
        if found:
            best = min(found, key=lambda f: abs(f["amount"] - abs(booking["amount"])))
            booking["status"], booking["ref"] = "fixed", best["id"]

    # The same amount leaving one own account and arriving at another is a transfer.
    incoming = [t for t in pending if t["status"] == "income"]
    for booking in pending:
        if booking["status"] != "open":
            continue
        for other in incoming:
            if (
                other["status"] == "income"
                and other["account"] != booking["account"]
                and abs(other["amount"] + booking["amount"]) < 0.005
                and _days_apart(other["date"], booking["date"]) <= 3
            ):
                booking["status"] = other["status"] = "transfer"
                break

    _skip_paypal_debits(data, pending, paypal)

    for booking in pending:
        if booking["status"] != "open":
            continue
        rule = data["rules"].get(merchant_key(booking["name"], booking["text"]))
        if rule == "ignored":
            booking["status"] = "ignored"
        elif rule in data["budgets"]:
            booking["status"], booking["ref"] = "budget", rule


def _skip_paypal_debits(
    data: dict[str, Any], pending: list[dict[str, Any]], paypal: frozenset[str]
) -> None:
    """Count a PayPal purchase once.

    It shows up twice: in the PayPal account, with the name of the shop, and a few
    days later as a direct debit of PayPal on the bank account. The purchase counts,
    the debit becomes a transfer. Each purchase explains one debit only.
    """
    if not paypal:
        return
    purchases = [
        t
        for t in data["transactions"].values()
        if t["account"] in paypal and t["amount"] < 0 and t["status"] != "transfer"
    ]
    used = {t["purchase"] for t in data["transactions"].values() if t.get("purchase")}
    for debit in pending:
        if (
            debit["account"] in paypal
            or debit["amount"] > 0
            or debit["status"] not in ("open", "fixed")
            or debit["receipt"]
            or "paypal" not in f"{debit['name']} {debit['text']}".lower()
        ):
            continue
        booked = parse_date(debit["date"])
        fitting = [
            t
            for t in purchases
            if t["id"] not in used
            and abs(t["amount"] - debit["amount"]) < 0.005
            and (bought := parse_date(t["date"]))
            and booked
            and -1 <= (booked - bought).days <= PAYPAL_MAX_DAYS
        ]
        if not fitting:
            continue
        purchase = min(fitting, key=lambda t: _days_apart(t["date"], debit["date"]))
        used.add(purchase["id"])
        if debit["status"] == "fixed" and purchase["status"] == "open" and not purchase["manual"]:
            purchase["status"], purchase["ref"] = "fixed", debit["ref"]
        debit["status"], debit["ref"], debit["purchase"] = "transfer", None, purchase["id"]


def release(data: dict[str, Any], ref: str, *, only_automatic: bool = False) -> None:
    """Undo the assignments to an item that changed or is gone."""
    for booking in data["transactions"].values():
        if booking["ref"] == ref and not (only_automatic and booking["manual"]):
            booking["status"] = "open" if booking["amount"] < 0 else "income"
            booking["ref"] = None
            booking["manual"] = False


def _days_apart(first: str, second: str) -> int:
    one, two = parse_date(first), parse_date(second)
    return abs((one - two).days) if one and two else 9999


def link_receipts(data: dict[str, Any]) -> None:
    """Pair receipts and card payments one to one: same amount, at most 3 days apart."""
    free_bookings = [
        t
        for t in data["transactions"].values()
        if t["amount"] < 0 and not t["receipt"] and t["status"] in ("open", "budget")
    ]
    for receipt in sorted(data["receipts"].values(), key=lambda r: r["date"]):
        if receipt["transaction"]:
            continue
        fitting = [
            t
            for t in free_bookings
            if not t["receipt"]
            and abs(-t["amount"] - receipt["total"]) < 0.005
            and _days_apart(t["date"], receipt["date"]) <= RECEIPT_MAX_DAYS
        ]
        if fitting:
            best = min(fitting, key=lambda t: _days_apart(t["date"], receipt["date"]))
            best["receipt"], receipt["transaction"] = receipt["id"], best["id"]


def unlink_receipt(data: dict[str, Any], receipt: dict[str, Any]) -> None:
    """Separate a receipt from its card payment."""
    booking = data["transactions"].get(receipt["transaction"] or "")
    if booking:
        booking["receipt"] = None
    receipt["transaction"] = None


def suggestions(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Find payments that come back every month but are not planned yet."""
    groups: dict[tuple[str, bool], list[dict[str, Any]]] = {}
    for booking in data["transactions"].values():
        if booking["status"] in ("open", "income") and not booking["receipt"]:
            key = merchant_key(booking["name"], booking["text"])
            if key:
                groups.setdefault((key, booking["amount"] > 0), []).append(booking)
    result = []
    for (key, income), found in groups.items():
        kind = "income" if income else "expense"
        if f"{kind}:{key}" in data["dismissed"]:
            continue
        months = {t["date"][:7] for t in found}
        amounts = [abs(t["amount"]) for t in found]
        middle = median(amounts)
        if len(months) < 2 or len(found) != len(months):
            continue
        if any(abs(a - middle) > middle * (0.15 if income else 0.05) for a in amounts):
            continue
        last = max(found, key=lambda t: t["date"])
        label = last["name"] or key.title()
        result.append(
            {
                "key": f"{kind}:{key}",
                "kind": kind,
                "name": label,
                "match": label.lower(),
                "amount": abs(last["amount"]),
                "day": int(median(int(t["date"][8:10]) for t in found)),
                "months": len(months),
            }
        )
    return sorted(result, key=lambda s: (s["kind"] != "income", -s["amount"]))


# --- receipts ----------------------------------------------------------------


def extract_json(text: Any) -> Any:
    """Read JSON from an AI answer, also when it is wrapped in Markdown."""
    if isinstance(text, dict | list):
        return text
    text = str(text)
    starts = [i for i in (text.find("{"), text.find("[")) if i >= 0]
    if not starts:
        raise ValueError("no JSON in answer")
    return json.JSONDecoder().raw_decode(text[min(starts) :])[0]


def build_receipt(answer: Any, budgets: dict[str, dict], today: date) -> dict[str, Any] | None:
    """Turn the AI answer into a clean receipt. None if there is nothing usable."""
    if not isinstance(answer, dict) or answer.get("readable") is False:
        return None
    by_name = {b["name"].casefold(): key for key, b in budgets.items()}
    items = []
    for row in (answer.get("items") or [])[:200]:
        if not isinstance(row, dict):
            continue
        amount = to_amount(row.get("amount"))
        if amount:
            items.append(
                {
                    "name": str(row.get("name") or "?").strip()[:80],
                    "amount": amount,
                    "budget": by_name.get(str(row.get("budget") or "").strip().casefold()),
                }
            )
    total = to_amount(answer.get("total")) or round(sum(i["amount"] for i in items), 2)
    if not items and not total:
        return None
    day = parse_date(answer.get("date"))
    guessed = day is None or day > today or (today - day).days > 730
    return {
        "date": (today if guessed else day).isoformat(),
        "date_guessed": guessed,
        "store": str(answer.get("store") or "?").strip()[:40],
        "total": total,
        "items": items,
    }


def receipt_rest(receipt: dict[str, Any]) -> float:
    """Return the part of the total the items do not explain."""
    return round(receipt["total"] - sum(i["amount"] for i in receipt["items"]), 2)


def find_duplicate(data: dict[str, Any], receipt: dict[str, Any]) -> str | None:
    """Return the id of the same receipt if it was scanned before."""
    for key, known in data["receipts"].items():
        if (
            known["date"] == receipt["date"]
            and abs(known["total"] - receipt["total"]) < 0.005
            and known["store"].casefold() == receipt["store"].casefold()
        ):
            return key
    return None


# --- summary -----------------------------------------------------------------


def spending(data: dict[str, Any], month: str) -> dict[str | None, float]:
    """Return what was spent per budget in a month (YYYY-MM). None = not assigned.

    A card payment with a receipt counts only once, through the receipt.
    """
    result: dict[str | None, float] = {}

    def add(budget: str | None, amount: float) -> None:
        budget = budget if budget in data["budgets"] else None
        result[budget] = round(result.get(budget, 0) + amount, 2)

    for receipt in data["receipts"].values():
        if receipt["date"].startswith(month):
            for item in receipt["items"]:
                add(item["budget"], item["amount"])
            if rest := receipt_rest(receipt):
                add(None, rest)
    for booking in data["transactions"].values():
        if booking["receipt"] or not booking["date"].startswith(month):
            continue
        if booking["status"] == "budget":
            add(booking["ref"], -booking["amount"])
        elif booking["status"] == "open":
            add(None, -booking["amount"])
    return result


def summarize(data: dict[str, Any], today: date) -> dict[str, Any]:
    """Calculate everything the cockpit and the sensors show."""
    month = today.strftime("%Y-%m")
    income = fixed = reserve = yearly = 0.0
    for item in data["fixed"].values():
        per_month = item["amount"] / RHYTHMS[item["rhythm"]]
        if item["kind"] == "income":
            if is_due_in(item, today.month):
                income += item["amount"]
            continue
        yearly += per_month * 12
        if item["rhythm"] == "monthly":
            fixed += item["amount"]
        else:
            # Rare bills are spread over the months instead of hurting in one of them.
            reserve += per_month

    spent = spending(data, month)
    unassigned = spent.pop(None, 0.0)
    planned = sum(max(b["amount"], spent.get(k, 0)) for k, b in data["budgets"].items())

    paid = paid_periods(data)
    upcoming = []
    for key, item in data["fixed"].items():
        if item["kind"] == "income":
            continue
        for due in due_dates(item, today - timedelta(days=5), today + timedelta(days=14)):
            if due.isoformat() not in paid[key]:
                upcoming.append(
                    {
                        "id": key,
                        "name": item["name"],
                        "amount": item["amount"],
                        "due": due.isoformat(),
                        "overdue": due < today,
                    }
                )
    upcoming.sort(key=lambda u: (u["due"], u["name"]))

    history = []
    for back in range(5, -1, -1):
        year, number = _shift(today.year, today.month, -back)
        label = f"{year}-{number:02d}"
        history.append({"month": label, "spent": round(sum(spending(data, label).values()), 2)})

    return {
        "month": month,
        "income": round(income, 2),
        "fixed": round(fixed, 2),
        "reserve": round(reserve, 2),
        "budgets_planned": round(planned, 2),
        "budgets_spent": round(sum(spent.values()), 2),
        "unassigned": round(unassigned, 2),
        "free": round(income - fixed - reserve - planned - unassigned, 2),
        "yearly": round(yearly, 2),
        "spent": spent,
        "upcoming": upcoming,
        "upcoming_total": round(sum(u["amount"] for u in upcoming), 2),
        "open_count": sum(
            t["status"] == "open" and not t["receipt"] for t in data["transactions"].values()
        ),
        "history": history,
    }
