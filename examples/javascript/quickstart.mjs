// OpenSooq API quickstart. Node 18+ (built-in fetch), no dependencies.
//   RAPIDAPI_KEY=... node quickstart.mjs camry sa

const HOST = 'opensooq.p.rapidapi.com';

async function get(path, params = {}) {
  const url = new URL(`https://${HOST}${path}`);
  for (const [key, value] of Object.entries(params)) {
    if (value != null) url.searchParams.set(key, value);
  }
  const res = await fetch(url, {
    headers: { 'x-rapidapi-host': HOST, 'x-rapidapi-key': process.env.RAPIDAPI_KEY },
  });
  if (!res.ok) throw new Error(`OpenSooq API ${res.status}: ${await res.text()}`);
  return (await res.json()).data;
}

const [text = 'camry', country = 'sa'] = process.argv.slice(2);

// /autocomplete returns the search parameters of each suggestion; the ids differ by market.
const { suggestions } = await get('/autocomplete', { country, query: text });
const match = suggestions.find((s) => s.type === 'taxonomy');
if (!match) throw new Error(`No OpenSooq category matches "${text}" in ${country}`);

const { total, listings } = await get('/search', { country, lang: 'en', ...match.search_params });
console.log(`${match.label.replaceAll('*', '')} in ${country}: ${total} listings`);
for (const listing of listings) {
  const year = listing.highlightsObject?.Car_Year?.[0]?.value ?? '';
  console.log(`${(listing.price_amount ?? '-').padStart(14)}  ${year.padEnd(4)}  ${listing.city_label.padEnd(10)}  ${listing.title.slice(0, 40)}`);
}
