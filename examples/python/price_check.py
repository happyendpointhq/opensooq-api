"""Check OpenSooq's own price table for a car model against live and sold listings.

    python price_check.py camry --country sa

/price-insights publishes a min / average / max price per model year. This also reads the
live listings (/search) and the archive of sold listings (/sold-listings, with each car's
last asking price) and prints all three per year. Calls: 2 + --pages for each of live
and sold.
"""

import argparse
import csv
import re
from collections import defaultdict

from client import amount, car_year, get, median, scope

parser = argparse.ArgumentParser()
parser.add_argument("text", nargs="?", default="camry")
parser.add_argument("--country", default="sa")
parser.add_argument("--pages", type=int, default=2, help="pages of 30 for live and for sold")
parser.add_argument("--out", default="price_check.csv")
args = parser.parse_args()

label, params = scope(args.country, args.text)
insights = get("/price-insights", country=args.country, lang="en", **params)
currency = insights["currency"]
print(f"{label}, {args.country}: {insights['total']} listings, prices in {currency}")

# The per-year table is in seo_data.table_data. Use it, not the counts under seo_data.fields,
# whose average prices did not match the table in our tests.
table = {}
for row in (insights.get("seo_data") or {}).get("table_data") or []:
    year = re.search(r"(19|20)\d\d", row["label"])
    if year:
        table[int(year.group())] = {k: amount(row[k])[0] for k in ("min_price", "avg_price", "max_price")}


def prices_by_year(path):
    found, seen = defaultdict(list), set()
    for page in range(1, args.pages + 1):
        data = get(path, country=args.country, lang="en", page=page, **params)
        for listing in data["listings"]:
            if listing["id"] in seen:
                continue
            seen.add(listing["id"])
            price, cur = amount(listing.get("price_amount"))
            if price and cur == currency and car_year(listing):
                found[car_year(listing)].append(price)
        if page >= data["pages"]:
            break
    return found


live = prices_by_year("/search")
sold = prices_by_year("/sold-listings")

rows = []
for year in sorted(set(table) | set(live) | set(sold), reverse=True):
    t = table.get(year, {})
    rows.append(
        {
            "year": year,
            "table_min": t.get("min_price"),
            "table_avg": t.get("avg_price"),
            "table_max": t.get("max_price"),
            "live_median": median(live.get(year, [])),
            "live_count": len(live.get(year, [])),
            "sold_median": median(sold.get(year, [])),
            "sold_count": len(sold.get(year, [])),
        }
    )


def fmt(value):
    return f"{value:>9,.0f}" if value else f"{'-':>9}"


print(f"\n{'year':<6}{'table avg':>10}{'live median':>13}{'sold median':>13}   counts (live / sold)")
for r in rows:
    print(f"{r['year']:<6}{fmt(r['table_avg']):>10}{fmt(r['live_median']):>13}{fmt(r['sold_median']):>13}   {r['live_count']} / {r['sold_count']}")

with open(args.out, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["year"])
    writer.writeheader()
    writer.writerows(rows)
print(f"\nWrote {len(rows)} rows to {args.out}")
