"""Compare one car model's price table across OpenSooq markets.

    python compare_markets.py camry --markets sa,ae,kw,jo

Two calls per market: /autocomplete (the taxonomy ids differ by market) and /price-insights.
Prices stay in each market's own currency; convert them yourself with the rate you trust.
"""

import argparse
import re

from client import amount, get, scope

parser = argparse.ArgumentParser()
parser.add_argument("text", nargs="?", default="camry")
parser.add_argument("--markets", default="sa,ae,kw", help="comma-separated: jo,sa,ae,kw,qa,bh,om,iq")
args = parser.parse_args()

averages, currencies, totals = {}, {}, {}
for market in args.markets.split(","):
    try:
        _, params = scope(market, args.text)
    except SystemExit as missing:
        print(missing)
        continue
    insights = get("/price-insights", country=market, lang="en", **params)
    currencies[market], totals[market] = insights["currency"], insights["total"]
    for row in (insights.get("seo_data") or {}).get("table_data") or []:
        year = re.search(r"(19|20)\d\d", row["label"])
        if year:
            averages.setdefault(int(year.group()), {})[market] = amount(row["avg_price"])[0]

markets = list(currencies)
print(f"Average asking price of a {args.text} by model year, from each market's price table\n")
print("year  " + "".join(f"{m + ' (' + currencies[m] + ')':>14}" for m in markets))
for year in sorted(averages, reverse=True):
    cells = "".join(f"{averages[year][m]:>14,.0f}" if m in averages[year] else f"{'-':>14}" for m in markets)
    print(f"{year}  {cells}")
print("\nlistings: " + ", ".join(f"{m} {totals[m]}" for m in markets))
print("Each table lists only the model years that market's summary picked, not every year.")
