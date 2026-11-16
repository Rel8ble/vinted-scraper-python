# Vinted scraper in Python: listings, prices and brands from 23 Vinted sites as JSON

Python examples for getting Vinted search results (title, brand, size, condition, price, buyer-protection total, photos, seller id) as JSON or CSV, using the [Vinted Search Scraper](https://apify.com/rel8ble/vinted-search-scraper) actor on Apify. Works on vinted.fr, .de, .co.uk, .com, .it, .es, .nl, .pl and the other country sites. No Vinted account, no browser.

> I built this actor; it's a paid tool on Apify ($0.15 per 1,000 listings, no start fee).

## What's in this repo

- `example.py`: a deal finder. It searches one item on several country sites, works out the median asking price per site and lists everything under 60% of it.
- `requirements.txt`: just `apify-client`.

## Quick start

```bash
pip install -r requirements.txt
export APIFY_TOKEN=<YOUR_APIFY_TOKEN>      # PowerShell: $env:APIFY_TOKEN="<YOUR_APIFY_TOKEN>"
python example.py "nike air force 1" fr de it
```

## Minimal call

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/vinted-search-scraper").call(run_input={
    "searchQueries": ["nike"],
    "countries": ["fr"],
    "maxItems": 20,
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["price"], item["currency"], item["brand"], item["size"], item["conditionCode"], item["url"])
```

Node version:

```js
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('rel8ble/vinted-search-scraper').call({ searchQueries: ['nike'], countries: ['fr'], maxItems: 20 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.map((i) => `${i.price} ${i.currency} ${i.title}`));
```

You can also pass Vinted catalog URLs instead of keywords: `"startUrls": ["https://www.vinted.de/catalog/1231-men-shoes/brand/53-nike"]`.

## Main input fields

| Field | What it does |
|---|---|
| `searchQueries` | Keywords, one search each |
| `countries` | Site codes: `fr`, `de`, `co.uk`, `com`, `it`, `es`, `nl`, `pl`, `be`, `at`, `lt`, `cz`, `se`, `pt` and more |
| `startUrls` | Vinted search or catalog URLs, used as-is |
| `brands`, `sizes`, `colors`, `categoryIds` | Filters (category id = the number in a `/catalog/` URL) |
| `conditions` | `new_with_tags`, `new_without_tags`, `very_good`, `good`, `satisfactory` |
| `priceMin`, `priceMax` | Price range in the site's currency |
| `sort` | `relevance`, `newest_first`, `price_low_to_high`, `price_high_to_low` |
| `maxItems` | Cap on listings |
| `includeDetails` | Adds description, category path, colour, material, all photos, upload time, seller rating (slower) |

## Sample output

One real row from a 28 Oct 2026 run (`searchQueries: ["nike"]`, `countries: ["fr"]`), photo URLs trimmed:

```json
{
  "id": "10566968584",
  "url": "https://www.vinted.fr/items/10566968584-veste-nike",
  "title": "Veste Nike",
  "brand": "Nike",
  "size": "S",
  "condition": "Bon état",
  "conditionCode": "good",
  "price": 10,
  "currency": "EUR",
  "discountedPrice": null,
  "buyerProtectionFee": 1.2,
  "totalPrice": 11.2,
  "favouritesCount": 0,
  "isPromoted": false,
  "sellerId": "3157150288",
  "sellerIsBusiness": false,
  "country": "fr",
  "domain": "www.vinted.fr",
  "searchQuery": "nike",
  "position": 1,
  "scrapedAt": "2026-10-28T09:17:25.091Z"
}
```

## Price and limits

- **$0.15 per 1,000 listings**, details included, no start fee. A 20-listing check costs 0.3 cents.
- Vinted caps one search at 960 listings. The actor's deep search (on by default) splits bigger searches by condition, category, price band and colour and merges them, so large searches come back close to Vinted's full count.
- EU country sites share much of their stock: deduplicate on `id` when you search several (the example does).
- Vinted's keyword search is loose; use `brands` and `categoryIds` for clean results.
- With `includeDetails`, expect tens of listings a minute, because Vinted rate-limits item pages.
- No usernames, names or locations are returned, only the numeric seller id. Emails and phone numbers in descriptions are masked.

## Links

- Actor on the Apify Store: https://apify.com/rel8ble/vinted-search-scraper
- Bugs or missing fields: the Issues tab on the actor page
- Need a custom scraper or a ready dataset? https://www.fiverr.com/rel8ble

License: MIT
