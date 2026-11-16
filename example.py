"""Vinted deal finder: flag listings priced well below the going rate.

Searches one item on several Vinted country sites through the
Vinted Search Scraper actor on Apify, works out the median asking
price per site, and prints every listing under 60% of that median.

Usage:
    pip install -r requirements.txt
    export APIFY_TOKEN=<YOUR_APIFY_TOKEN>
    python example.py "nike air force 1" fr de it
"""
import os
import statistics
import sys
from collections import defaultdict

from apify_client import ApifyClient

THRESHOLD = 0.6  # flag listings below 60% of the site's median price


def main() -> None:
    query = sys.argv[1] if len(sys.argv) > 1 else "nike air force 1"
    countries = sys.argv[2:] or ["fr", "de", "it"]

    client = ApifyClient(os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>"))
    run = client.actor("rel8ble/vinted-search-scraper").call(run_input={
        "searchQueries": [query],
        "countries": countries,
        "conditions": ["new_with_tags", "new_without_tags", "very_good"],
        "sort": "newest_first",
        "maxItems": 300,
    })

    by_site = defaultdict(list)
    seen = set()
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        if item["id"] in seen or item.get("price") is None:
            continue  # EU sites share stock, so drop repeats
        seen.add(item["id"])
        by_site[item["country"]].append(item)

    for country, items in sorted(by_site.items()):
        median = statistics.median(i["price"] for i in items)
        cheap = sorted((i for i in items if i["price"] < median * THRESHOLD),
                       key=lambda i: i["price"])
        currency = items[0]["currency"]
        print(f"\nvinted.{country}: {len(items)} listings, median {median:.2f} {currency}, "
              f"{len(cheap)} under {THRESHOLD:.0%}")
        for i in cheap[:10]:
            print(f"  {i['price']:>7.2f} {currency}  total {i['totalPrice']:.2f}  "
                  f"{i['conditionCode']:<17} size {i['size'] or '-':<6} {i['url']}")


if __name__ == "__main__":
    main()
