# Sample responses

Example `200` responses for six OpenSooq API endpoints, copied from the API's public
documentation (Jordan, `country=jo`). Long arrays are cut to their first three items, and
seller names, usernames, ids, avatars and phone fields are removed. Field names and values
are otherwise unchanged. File names follow the endpoint path.

| File | Request |
|---|---|
| `markets.json` | `GET /markets` |
| `autocomplete.json` | `GET /autocomplete?country=jo&query=camry` |
| `search.json` | `GET /search?country=jo` (listing rows) |
| `sold-listings.json` | `GET /sold-listings?country=jo` |
| `price-insights.json` | `GET /price-insights?country=jo` (Toyota Camry) |
| `listing-details.json` | `GET /listing-details?country=jo&listing_id=252722253` |

They are useful for writing parsers and tests before you subscribe. Live data changes
daily, so do not hard-code these values.
