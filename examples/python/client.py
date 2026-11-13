"""Minimal client for the OpenSooq API on RapidAPI.

Set RAPIDAPI_KEY in your environment (or in a .env file at the repo root).
"""

import os

import requests

HOST = "opensooq.p.rapidapi.com"


def _load_dotenv():
    """Read RAPIDAPI_KEY from a .env in the current folder or the repo root, if present."""
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    for path in (".env", os.path.join(root, ".env")):
        if os.path.exists(path):
            for line in open(path, encoding="utf-8"):
                key, sep, value = line.strip().partition("=")
                if sep and value and not key.startswith("#"):
                    os.environ.setdefault(key.strip(), value.strip())


_load_dotenv()


def get(path, **params):
    """GET an endpoint and return the `data` object of the response."""
    key = os.environ.get("RAPIDAPI_KEY")
    if not key:
        raise SystemExit("Set RAPIDAPI_KEY first (see .env.example).")
    response = requests.get(
        f"https://{HOST}{path}",
        params={k: v for k, v in params.items() if v is not None},
        headers={"x-rapidapi-host": HOST, "x-rapidapi-key": key},
        timeout=60,
    )
    response.raise_for_status()
    body = response.json()
    if not body.get("success", True):
        raise RuntimeError(f"{path} failed: {body}")
    return body["data"]


def scope(country, text):
    """Turn typed text ("camry") into the search parameters of the best category match,
    using /autocomplete. The taxonomy ids differ between markets, so look them up per
    country. Returns (label, params) or raises when nothing matches."""
    suggestions = get("/autocomplete", country=country, query=text)["suggestions"]
    match = next((s for s in suggestions if s["type"] == "taxonomy"), None)
    if not match:
        raise SystemExit(f"No OpenSooq category matches {text!r} in {country}.")
    return match["label"].replace("*", ""), match["search_params"]


def amount(text):
    """Prices are display strings such as "21,000 SAR". Returns (number, currency).
    An average can be published as "NaN JOD", which float() would accept, so it is
    rejected here."""
    if not text:
        return None, None
    value, _, currency = text.strip().rpartition(" ")
    value = value.replace(",", "")
    if not value.replace(".", "", 1).isdigit():
        return None, currency or None
    return float(value), currency


def car_year(listing):
    """The model year from highlightsObject. The `highlights` text shows it as "2,012", and
    a listing without a year carries {"id": 9, "label": "Year"} with no value."""
    years = (listing.get("highlightsObject") or {}).get("Car_Year") or []
    value = years[0].get("value") if years else None
    return int(value) if value and str(value).isdigit() else None


def km(listing):
    """Exact mileage. The Kilometers_Cars highlight is only a bucket ("+200,000")."""
    value = listing.get("kilometers_Cars_value_i")
    return int(value) if value not in (None, "") else None


def median(values):
    values = sorted(values)
    if not values:
        return None
    mid = len(values) // 2
    return values[mid] if len(values) % 2 else (values[mid - 1] + values[mid]) / 2
