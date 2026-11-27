#!/usr/bin/env python3
"""Refresh App Store rating/count/version in _config.yml.

Mirrors the old client-side JSONP logic: sum userRatingCount across
storefronts, take the count-weighted average rating. Version comes from
the US storefront. Writes the three keys back into _config.yml, leaving
everything else (comments, order, formatting) untouched.

Run from the repo root:  python3 scripts/update_ratings.py
"""

import json
import re
import sys
import time
import urllib.request
from pathlib import Path

APP_ID = 1494197457
CONFIG = Path(__file__).resolve().parent.parent / "_config.yml"

# Same storefront set the old inline JSONP used.
COUNTRIES = (
    "us cn gb ca au jp kr de fr it es ru br in nl mx tw hk sg th id ph vn "
    "se ch pl tr ua sa ae at be dk no fi pt cz gr il nz za ie ro hu cl ar "
    "co pe kw qa eg ma lk pk bd kz lt lv ee hr si sk bg rs lu is"
).split()

UA = "kev-ratings-bot/1.0 (+https://github.com/KEV-App/kevLandingPage)"


def lookup(country):
    url = f"https://itunes.apple.com/{country}/lookup?id={APP_ID}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.load(resp)
    results = data.get("results") or []
    return results[0] if results else None


def collect():
    total = 0
    weighted = 0.0
    version = None
    for co in COUNTRIES:
        try:
            r = lookup(co)
        except Exception as e:  # noqa: BLE001 - one bad storefront must not abort the run
            print(f"  {co}: skipped ({e})", file=sys.stderr)
            continue
        if not r:
            continue
        n = r.get("userRatingCount") or 0
        a = r.get("averageUserRating") or 0
        total += n
        weighted += a * n
        if co == "us":
            version = r.get("version")
        time.sleep(0.1)  # be polite to the endpoint
    return total, weighted, version


def set_key(text, key, value):
    pattern = re.compile(rf'^({re.escape(key)}:\s*)"[^"]*"', re.MULTILINE)
    if not pattern.search(text):
        print(f"  warning: key {key!r} not found in _config.yml", file=sys.stderr)
        return text
    return pattern.sub(rf'\g<1>"{value}"', text, count=1)


def main():
    total, weighted, version = collect()
    if total <= 0:
        print("No rating data fetched; leaving _config.yml unchanged.", file=sys.stderr)
        return 0

    rating = f"{weighted / total:.1f}"
    count = f"{total:,}"
    print(f"rating={rating} count={count} version={version or '(unchanged)'}")

    text = CONFIG.read_text(encoding="utf-8")
    text = set_key(text, "app_rating", rating)
    text = set_key(text, "app_rating_count", count)
    if version:
        text = set_key(text, "app_version", version)
    CONFIG.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
