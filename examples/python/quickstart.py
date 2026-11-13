"""Search OpenSooq for a car model in one market.

    python quickstart.py camry sa

Markets: jo (Jordan), sa (Saudi Arabia), ae (UAE), kw (Kuwait), qa (Qatar), bh (Bahrain),
om (Oman), iq (Iraq).
"""

import sys

from client import amount, car_year, get, km, scope

text = sys.argv[1] if len(sys.argv) > 1 else "camry"
country = sys.argv[2] if len(sys.argv) > 2 else "sa"

# 1. /autocomplete turns "camry" into the category and make/model facets search takes.
label, params = scope(country, text)
print(f"{label}: {params}")

# 2. The listings, 30 per page.
results = get("/search", country=country, lang="en", **params)
print(f"{results['total']} listings, page 1 of {results['pages']}\n")
for listing in results["listings"]:
    price, currency = amount(listing.get("price_amount"))
    mileage = km(listing)
    print(
        f"{price or 0:>10,.0f} {currency or '':<4} {car_year(listing) or '':<5} "
        f"{mileage if mileage is not None else '-':>8} km  {listing['city_label']:<10} "
        f"{listing['posted_at']:<16} {listing['title'][:40]}"
    )
