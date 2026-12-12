#!/usr/bin/env python3
"""Validate the dashboard's aggregate CSVs and rebuild its browser data bundle.

Run from the repository root with: python scripts/build_dashboard_data.py
The script uses only Python's standard library and writes data/dashboard-data.js.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUT = DATA / "dashboard-data.js"


def load_csv(filename: str, required: set[str]) -> list[dict[str, str]]:
    path = DATA / filename
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{filename} is missing columns: {', '.join(sorted(missing))}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{filename} contains no data rows")
    return rows


def number(row: dict[str, str], key: str, filename: str, *, optional: bool = False):
    raw = (row.get(key) or "").strip()
    if optional and raw == "":
        return None
    try:
        value = float(raw)
    except ValueError as exc:
        raise ValueError(f"Invalid {key} value in {filename}: {raw!r}") from exc
    if not value == value or value in (float("inf"), float("-inf")):
        raise ValueError(f"Non-finite {key} value in {filename}: {raw!r}")
    return value


def whole(value: float, field: str, filename: str) -> int:
    if value < 0 or not value.is_integer():
        raise ValueError(f"{field} must be a non-negative whole number in {filename}")
    return int(value)


def build_months() -> list[dict]:
    filename = "monthly_metrics.csv"
    rows = load_csv(filename, {"month", "orders", "eligible_delivered", "on_time_delivered", "on_time_rate_pct"})
    result = []
    seen = set()
    for row in rows:
        month = row["month"].strip()
        if len(month) != 7 or month[4] != "-" or not month[:4].isdigit() or not month[5:].isdigit():
            raise ValueError(f"Invalid YYYY-MM month in {filename}: {month!r}")
        if month in seen:
            raise ValueError(f"Duplicate month in {filename}: {month}")
        seen.add(month)
        orders = whole(number(row, "orders", filename), "orders", filename)
        eligible = number(row, "eligible_delivered", filename, optional=True)
        on_time = number(row, "on_time_delivered", filename, optional=True)
        rate = number(row, "on_time_rate_pct", filename, optional=True)
        result.append({"m": month, "o": orders,
                       "e": None if eligible is None else whole(eligible, "eligible_delivered", filename),
                       "t": None if on_time is None else whole(on_time, "on_time_delivered", filename),
                       "r": rate})
    return result


def build_categories() -> list[dict]:
    filename = "category_metrics.csv"
    rows = load_csv(filename, {"category", "orders", "merchandise_value_brl"})
    result = []
    seen = set()
    for row in rows:
        name = row["category"].strip()
        if not name or name.casefold() in seen:
            raise ValueError(f"Missing or duplicate category in {filename}: {name!r}")
        seen.add(name.casefold())
        result.append({"n": name,
                       "o": whole(number(row, "orders", filename), "orders", filename),
                       "v": number(row, "merchandise_value_brl", filename)})
    return result


def build_destinations() -> list[list]:
    filename = "state_performance.csv"
    required = {"state_code", "state_name", "orders", "unique_customers", "latitude", "longitude",
                "merchandise_value_brl", "freight_value_brl", "order_share_pct"}
    rows = load_csv(filename, required)
    result = []
    seen = set()
    for row in rows:
        code = row["state_code"].strip().upper()
        name = row["state_name"].strip()
        if not code or not name or code in seen:
            raise ValueError(f"Missing or duplicate state in {filename}: {code!r}")
        seen.add(code)
        orders = whole(number(row, "orders", filename), "orders", filename)
        customers = whole(number(row, "unique_customers", filename), "unique_customers", filename)
        latitude = number(row, "latitude", filename)
        longitude = number(row, "longitude", filename)
        if not (-34 <= latitude <= 6 and -74 <= longitude <= -32):
            raise ValueError(f"State coordinates are outside the expected Brazil bounds: {code}")
        result.append([code, name, orders, latitude, longitude,
                       number(row, "merchandise_value_brl", filename),
                       number(row, "freight_value_brl", filename),
                       number(row, "order_share_pct", filename), customers])
    return result


def main() -> None:
    payload = {"months": build_months(),
               "categories": build_categories(),
               "destinations": build_destinations()}
    bundle = "window.DASHBOARD_DATA = " + json.dumps(
        payload, ensure_ascii=False, separators=(",", ":"), allow_nan=False
    ) + ";
"
    OUTPUT.write_text(bundle, encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}: "
          f"{len(payload['months'])} months, {len(payload['categories'])} categories, "
          f"{len(payload['destinations'])} states.")


if __name__ == "__main__":
    main()
