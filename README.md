# OpenSooq API and Scraper

The OpenSooq API returns classifieds from opensooq.com as JSON, in eight markets: Saudi
Arabia, the UAE, Kuwait, Qatar, Bahrain, Oman, Jordan and Iraq. It covers cars, real estate,
phones, electronics, jobs and every other category: live listings with prices, mileage, model
year and location, an archive of sold listings with their last asking price, OpenSooq's own
price tables per model and year, full listing details, side-by-side comparisons, owner
reviews, seller profiles and ratings, shops, reels and map pins. It is a REST API, so you get
OpenSooq data in your own code without building and maintaining an OpenSooq scraper.

Built and maintained by [Happy Endpoint](https://happyendpoint.com/library/opensooq-api?utm_source=github&utm_medium=readme&utm_campaign=opensooq-api).

- Subscribe and test every endpoint on RapidAPI: https://rapidapi.com/happyendpoint/api/opensooq
- Product page: https://happyendpoint.com/library/opensooq-api?utm_source=github&utm_medium=readme&utm_campaign=opensooq-api

---

## At a glance

| | |
|---|---|
| Base URL | `https://opensooq.p.rapidapi.com` |
| Auth | `x-rapidapi-key` and `x-rapidapi-host` headers |
| Endpoints | 30, all `GET` |
| Markets | `sa` Saudi Arabia, `ae` UAE, `kw` Kuwait, `qa` Qatar, `bh` Bahrain, `om` Oman, `jo` Jordan, `iq` Iraq |
| Categories | Cars and other vehicles, real estate for sale and rent, devices, home, jobs, services and the rest of the OpenSooq tree |
| Language | `lang=en` or `lang=ar`; listing titles are mostly Arabic |
| Page size | 30 listings per page, with `total` and `pages` |
| Format | JSON, every response wrapped in `{"success": true, "data": {...}}` |

---

## What data you get

**Listings**
- Live listings by category, keywords, city, neighbourhood, make, model and trim facets, price, year and area ranges, and switches such as verified sellers, shops, photos or delivery
- The archive of sold and no-longer-available listings, with each one's last asking price
- Listings behind a pasted opensooq.com search link, property pins inside a map box, and listing videos (reels)

**Prices**
- OpenSooq's own price summary for a scope: lowest and highest price, and a minimum, average and maximum price table per make, model or model year

**Listing details**
- One listing in full: attributes with facet ids, photos and videos, price, location, live or sold
- Similar and recommended listings, and a side-by-side comparison of two or three listings

**Sellers, shops and reviews**
- Seller profiles, ratings and written reviews, seller listings on sale and sold, the shop directory and shop pages
- Owners' product reviews of cars and phones, and residents' neighbourhood reviews

**Reference data**
- Markets with their currencies, cities, neighbourhoods, the nearest city to a point, the category tree, filter options, autocomplete and trending searches

---

## Quick start

### 1. Get an API key

Subscribe on [RapidAPI](https://rapidapi.com/happyendpoint/api/opensooq). Current plans are listed there. Copy `.env.example` to `.env` and paste your key.

### 2. Make a request

`/autocomplete` turns typed text into the parameters a search takes. Category ids differ by
market, so ask in the market you search:

```bash
curl "https://opensooq.p.rapidapi.com/autocomplete?country=sa&query=camry" \
  -H "x-rapidapi-host: opensooq.p.rapidapi.com" \
  -H "x-rapidapi-key: YOUR_RAPIDAPI_KEY"

curl "https://opensooq.p.rapidapi.com/search?country=sa&lang=en&category_id=1729&subcategory_id=1731&facets=car_make:24985;car_model:27841" \
  -H "x-rapidapi-host: opensooq.p.rapidapi.com" \
  -H "x-rapidapi-key: YOUR_RAPIDAPI_KEY"
```

### Python

```bash
pip install -r requirements.txt
cd examples/python
python quickstart.py camry sa
```

```python
from client import amount, car_year, get, km, scope

label, params = scope("sa", "camry")  # category and make/model facets for this market
results = get("/search", country="sa", lang="en", **params)
for listing in results["listings"]:
    price, currency = amount(listing["price_amount"])  # "21,000 SAR" -> (21000.0, "SAR")
    print(price, currency, car_year(listing), km(listing), listing["city_label"])
```

### JavaScript

```bash
RAPIDAPI_KEY=your_key node examples/javascript/quickstart.mjs camry sa
```

---

## Example response

`GET /price-insights?country=jo` for Toyota, trimmed. Values are the example in the API's
public documentation. More responses are in [`samples/`](samples/).

```json
{
  "success": true,
  "data": {
    "total": 1830,
    "currency": "JOD",
    "minimum_price": "7,500 JOD",
    "maximum_price": "31,709 JOD",
    "seo_data": {
      "table_data": [
        {
          "id": 27841,
          "label": "Toyota Camry ",
          "min_price": "8,000 JOD",
          "max_price": "21,820 JOD",
          "avg_price": "NaN JOD",
          "link": "/en/cars/cars-for-sale/toyota/camry"
        }
      ]
    }
  }
}
```

Note the `"NaN JOD"` average. See "Things to know" below.

---

## Endpoints

Base URL: `https://opensooq.p.rapidapi.com`. Every endpoint except `/status`, `/markets`
and the two `-by-url` endpoints takes `country`.

### Reference

| Endpoint | Returns |
|---|---|
| `GET /markets` | Every market with its code, currencies, phone code and capital |
| `GET /cities` | A market's cities with the `city_id` search takes |
| `GET /neighborhoods` | A city's neighbourhoods with the `neighborhood_id` search takes |
| `GET /nearest-city` | The city nearest to a latitude and longitude |
| `GET /categories` | The category tree one level at a time, with listing counts and ids |
| `GET /search-filters` | The facets, ranges, switches and sorts a search scope offers |
| `GET /autocomplete` | Suggestions with listing counts and the search parameters each one runs |
| `GET /trending-searches` | A market's trending search terms |

### Listings

| Endpoint | Returns |
|---|---|
| `GET /search` | Live listings with every filter and sort |
| `GET /search-by-url` | The listings behind a pasted opensooq.com search link |
| `GET /sold-listings` | Sold and no-longer-available listings with their last asking price |
| `GET /price-insights` | The market's price summary and min, average and max price table for a scope |
| `GET /similar-listings` | Listings similar to, or recommended alongside, one listing |

### Listing details

| Endpoint | Returns |
|---|---|
| `GET /listing-details` | One listing in full by id |
| `GET /listing-details-by-url` | The same, from an OpenSooq listing link |
| `GET /listing-comparison` | Two or three listings side by side, with the differing rows flagged |

### Product reviews

| Endpoint | Returns |
|---|---|
| `GET /review-categories` | The review categories: cars, motorcycles, phones, tablets, neighbourhoods |
| `GET /product-reviews` | Ratings tables of makes and models, then written owner reviews |
| `GET /product-review-filters` | Make, model, trim and year ids for product reviews |

### Media and map

| Endpoint | Returns |
|---|---|
| `GET /reels` | Listing videos by category, city, seller or text |
| `GET /map-listings` | Property pins inside a latitude and longitude box, 500 per page |

### Sellers and shops

| Endpoint | Returns |
|---|---|
| `GET /seller-profile` | A seller's public profile by seller id |
| `GET /seller-profile-by-username` | The same, from a username or profile link |
| `GET /seller-search` | Sellers and shops by name, with their seller id |
| `GET /seller-listings` | A seller's listings on sale now, or sold |
| `GET /seller-rating` | A seller's star counts, average and feedback tags |
| `GET /seller-reviews` | A seller's written reviews, newest first |
| `GET /shops` | The shop directory by name, section, category and city |
| `GET /shop-details` | A shop's page: description, address, hours, phones as shown and gallery |
| `GET /status` | Service health |

---

## Things to know about the data

These come from running the examples against the live API on 28 October 2026, mostly on
Toyota Camry listings in Saudi Arabia (80 live, 348 sold). They are the mistakes that produce
wrong numbers rather than errors.

- **Category ids differ by market.** Cars for sale is `category_id=1729` in Saudi Arabia, 2979
  in the UAE, 1749 in Kuwait and 1775 in Jordan; the Toyota and Camry facet ids were the same.
  Resolve the scope with `/autocomplete` in each market; `client.scope()` does.
- **The price table covers a few model years, not all.** For the Saudi Camry it had 5 (2003,
  2006, 2010, 2014 and 2026), while live and sold listings spanned 1993 to 2026, and the
  years it picks differ by market. [`price_check.py`](examples/python/price_check.py) adds
  medians from live and sold listings for the rest.
- **Use `seo_data.table_data`, not `seo_data.fields`.** In the same response, the table put
  the 2014 Camry at 26,500 SAR on average and the field counts put it at 102,341. The
  `cheapest` block's min and average (1,439.73) did not match its own price label (5,400 SAR).
- **An average can be `"NaN JOD"`.** `client.amount()` returns `None` for it; a plain
  `float()` would accept it.
- **Averages are pulled by outliers.** The table's 2006 Camry average was 39,750 SAR while the
  live median was 18,500: one 2006 listing asked 150,000.
- **Plate-number ads appear among cars.** A listing selling special number plates ("لوحات
  مميزة") came back in the Saudi Camry search at 9,000 SAR, filed as a 2020 car. Check titles
  before you average.
- **Prices are display strings.** `price_amount` is `"21,000 SAR"`; parse it and check
  `price_currency_iso`, since a market can list prices in more than one currency.
- **The year in `highlights` has a comma.** The text reads "Toyota » Camry » 2,012 » Used".
  Take the year from `highlightsObject.Car_Year`, where a listing with no year has
  `{"id": 9, "label": "Year"}` and no `value`.
- **Mileage is what the seller typed.** `kilometers_Cars_value_i` gave 3,800 km for a 2004 Camry
  and 157 km for a 2019, most likely meaning thousands. The `Kilometers_Cars` highlight is only
  a bucket ("+200,000"), and sold rows carry no exact mileage at all.
- **Sold prices are last asking prices.** `/sold-listings` keeps the price a listing showed
  when it went, not a confirmed sale price. In our run they sat below live prices for most
  model years.
- **Sold rows carry a masked phone number.** None of the examples read it; leave it out of
  anything you store.
- **`posted_at` is relative for recent listings** ("50 minutes ago", "Yesterday") and
  `DD-MM-YYYY` after that. `inserted_date` is `YYYY-MM-DD` and easier to sort on.

---

## Examples in this repo

| File | What it does |
|---|---|
| [`examples/python/quickstart.py`](examples/python/quickstart.py) | Text to search scope with `/autocomplete`, then live listings with price, year, mileage and city |
| [`examples/python/price_check.py`](examples/python/price_check.py) | OpenSooq's price table next to the median of live listings and of sold listings, per model year, to CSV |
| [`examples/python/compare_markets.py`](examples/python/compare_markets.py) | One model's average asking price by year across markets, each in its own currency |
| [`examples/javascript/quickstart.mjs`](examples/javascript/quickstart.mjs) | The quickstart in Node 18+, no dependencies |
| [`samples/`](samples/) | Documented example responses for six endpoints |

---

## API or your own OpenSooq scraper

A homemade OpenSooq scraper works until the site changes its pages or its internal API, or
blocks the traffic, and then it returns nothing or the wrong fields, eight markets at a time.
This API returns the same listings as documented JSON, with the sold archive and price tables
alongside, so the work you keep is the analysis, not the parser. If you need a one-off export
or a recurring feed rather than API calls,
[contact us](https://happyendpoint.com/contact?utm_source=github&utm_medium=readme&utm_campaign=opensooq-api).

---

## Use it from Claude, Cursor or any MCP client

RapidAPI exposes every endpoint as an MCP tool, so an AI assistant can search OpenSooq without
code:

```json
{
  "mcpServers": {
    "opensooq": {
      "command": "npx",
      "args": [
        "mcp-remote",
        "https://mcp.rapidapi.com",
        "--header",
        "x-api-host: opensooq.p.rapidapi.com",
        "--header",
        "x-api-key: YOUR_RAPIDAPI_KEY"
      ]
    }
  }
}
```

| Client | Config path |
|---|---|
| Claude Desktop (macOS) | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop (Windows) | `%APPDATA%\Claude\claude_desktop_config.json` |
| Cursor | `~/.cursor/mcp.json` |
| Claude Code | `.mcp.json` in your project root |

---

## FAQ

### Is there an OpenSooq API?

OpenSooq does not publish a public developer API for its listings. This API, built and
maintained by Happy Endpoint and independent of OpenSooq, returns opensooq.com listings,
details, sold listings and price tables as REST and JSON.

### Which countries does it cover?

All eight OpenSooq markets: Saudi Arabia, the UAE, Kuwait, Qatar, Bahrain, Oman, Jordan and
Iraq. Every call names one with `country`, and `/markets` lists them with their currencies.

### Can I get sold prices from OpenSooq?

`/sold-listings` returns the archive of sold and no-longer-available listings with the last
asking price each one showed, by the same filters as the live search. It is not a record of
confirmed sale prices.

### Can I compare car prices across Gulf countries?

Yes. [`compare_markets.py`](examples/python/compare_markets.py) reads OpenSooq's price table for
one model in each market you name, and leaves the prices in each market's currency so you can
convert them at the rate you choose.

### How do I use the OpenSooq API in Python?

Install `requests`, set `RAPIDAPI_KEY`, and call the endpoints with the two RapidAPI headers.
[`examples/python/client.py`](examples/python/client.py) is a short client with helpers for
search scopes, prices, model years and mileage, and the other scripts in that folder are ready
to run.

### Is there a free OpenSooq API?

Plans, including what each one allows, are on the
[RapidAPI listing](https://rapidapi.com/happyendpoint/api/opensooq), where every endpoint can
also be tested in the browser.

### Where is the documentation?

Every endpoint, parameter and response is documented on the RapidAPI listing, and the endpoint
tables above summarise them. Example responses are in [`samples/`](samples/).

---

## Related repos

- [aqar-api](https://github.com/happyendpointhq/aqar-api) - Saudi property listings from Aqar
- [wasalt-api](https://github.com/happyendpointhq/wasalt-api) - Saudi real estate with REGA licence data
- [uae-real-estate-api](https://github.com/happyendpointhq/uae-real-estate-api) - asking versus paid prices in Dubai
- [yad2-api](https://github.com/happyendpointhq/yad2-api) - Israel listings with registered sale prices
- [awesome-alternative-data](https://github.com/happyendpointhq/awesome-alternative-data) - alternative data sources for investment research

---

## Disclaimer

Happy Endpoint is an independent provider. This project is **not affiliated
with, endorsed by, sponsored by, or connected to** any of the websites,
platforms, retailers, or marketplaces referenced here or reachable through the
underlying APIs.

All product names, brands, trademarks, and registered trademarks are the
property of their respective owners. Any reference to them is descriptive only,
to identify the subject matter of the data, and does not imply any association
or endorsement.

Users are responsible for ensuring their use of any data complies with
applicable laws and the terms of service of the relevant source.

---

## About Happy Endpoint

[Happy Endpoint](https://happyendpoint.com) builds and maintains real-time data
APIs for property portals, retailers, and marketplaces. All APIs are available on
RapidAPI with a free tier.

- Catalogue: [happyendpoint.com/library](https://happyendpoint.com/library)
- Datasets: [happyendpoint.com/datasets](https://happyendpoint.com/datasets)
- Documentation: [docs.happyendpoint.com](https://docs.happyendpoint.com)
- Contact: hello@happyendpoint.com

## Licence

MIT. See [LICENSE](LICENSE).
