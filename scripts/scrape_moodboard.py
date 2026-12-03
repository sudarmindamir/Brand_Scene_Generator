#!/usr/bin/env python3
"""
Zero-Auth Pinterest Moodboard Scraper for brand-scene-generator.

Reads a JSON file of curated brand journey columns & scene keywords, searches
for real Pinterest image URLs (i.pinimg.com) with automatic open-web editorial
fallback, validates HTTP 200 reachability, and writes an enriched JSON ready
for render_board.py.

Usage:
    python3 scripts/scrape_moodboard.py \
        --input scenes_keywords.json \
        --output scraped_moodboard.json \
        --per-query 2
"""

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Dict, List, Optional

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/124.0.0.0 Safari/537.36"
)


def fetch_url(url: str, timeout: int = 12) -> Optional[str]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", errors="ignore")
    except Exception:
        return None


def is_valid_image_url(url: str, timeout: int = 8) -> bool:
    """Verify the image URL returns HTTP 200 and an image content-type."""
    if not url.startswith("http"):
        return False
    req = urllib.request.Request(
        url,
        method="HEAD",
        headers={"User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            ctype = resp.headers.get("Content-Type", "").lower()
            return resp.status == 200 and ("image" in ctype or url.endswith((".jpg", ".jpeg", ".png", ".webp")))
    except Exception:
        # Some CDNs reject HEAD; fallback to lightweight ranged GET
        try:
            req_get = urllib.request.Request(
                url,
                headers={"User-Agent": USER_AGENT, "Range": "bytes=0-1024"},
            )
            with urllib.request.urlopen(req_get, timeout=timeout) as resp:
                ctype = resp.headers.get("Content-Type", "").lower()
                return resp.status in (200, 206) and ("image" in ctype or "pinimg.com" in url)
        except Exception:
            return False


def upgrade_pinimg_resolution(url: str) -> str:
    """Prefer 736x editorial resolution over tiny 236x thumbnails."""
    return re.sub(r"i\.pinimg\.com/\d+x/", "i.pinimg.com/736x/", url)


def search_bing_images(query: str, pinterest_only: bool = True, limit: int = 6) -> List[Dict[str, str]]:
    """Query Bing Images HTML endpoint (zero API key) and extract murl/purl pairs."""
    full_query = f"site:pinterest.com {query}" if pinterest_only else f"{query} editorial photography"
    encoded = urllib.parse.quote_plus(full_query)
    url = f"https://www.bing.com/images/search?q={encoded}&form=HDRSC2&first=1"
    html = fetch_url(url)
    if not html:
        return []

    results: List[Dict[str, str]] = []
    seen = set()

    # Extract JSON-encoded murl (image URL) and purl (source page URL) from Bing image cards
    matches = re.findall(r'murl&quot;:&quot;(https?://[^&]+?)&quot;.*?purl&quot;:&quot;(https?://[^&]+?)&quot;', html)
    if not matches:
        # Fallback regex for unescaped JSON payloads
        matches = re.findall(r'"murl":"(https?://[^"]+?)".*?"purl":"(https?://[^"]+?)"', html)

    for img_url, page_url in matches:
        img_url = img_url.replace("\\/", "/")
        page_url = page_url.replace("\\/", "/")

        if pinterest_only and "pinimg.com" not in img_url:
            continue
        if "pinimg.com" in img_url:
            img_url = upgrade_pinimg_resolution(img_url)

        if img_url in seen:
            continue
        seen.add(img_url)
        results.append({
            "image_url": img_url,
            "source_url": page_url,
            "source": "pinterest" if "pinimg.com" in img_url else "editorial_web",
        })
        if len(results) >= limit:
            break

    return results


def scrape_for_keyword(keyword: str, per_query: int = 2) -> List[Dict[str, str]]:
    """Fetch and HTTP-validate images from Pinterest first, falling back to open editorial web."""
    validated: List[Dict[str, str]] = []

    candidates = search_bing_images(keyword, pinterest_only=True, limit=per_query * 4)
    for item in candidates:
        if is_valid_image_url(item["image_url"]):
            validated.append(item)
        if len(validated) >= per_query:
            return validated

    # Fallback if Pinterest yielded fewer than requested
    if len(validated) < per_query:
        fallback_candidates = search_bing_images(keyword, pinterest_only=False, limit=per_query * 4)
        existing_urls = {v["image_url"] for v in validated}
        for item in fallback_candidates:
            if item["image_url"] in existing_urls:
                continue
            if is_valid_image_url(item["image_url"]):
                validated.append(item)
                existing_urls.add(item["image_url"])
            if len(validated) >= per_query:
                break

    return validated


def main() -> None:
    parser = argparse.ArgumentParser(description="Scrape Pinterest moodboard images for curated brand scenes.")
    parser.add_argument("--input", required=True, help="Path to input scenes_keywords.json")
    parser.add_argument("--output", required=True, help="Path to output scraped_moodboard.json")
    parser.add_argument("--per-query", type=int, default=2, help="Validated images to fetch per keyword (default: 2)")
    parser.add_argument("--delay", type=float, default=0.8, help="Polite delay between queries in seconds")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)

    total_images = 0
    for col in data.get("columns", []):
        col_images = []
        seen_col_urls = set()

        for scene in col.get("scenes", []):
            kw = scene.get("keyword", "").strip()
            if not kw:
                continue
            print(f"[Scraping] {col.get('stage', 'Stage')} -> {kw}")
            imgs = scrape_for_keyword(kw, per_query=args.per_query)
            scene["images"] = imgs
            for img in imgs:
                if img["image_url"] not in seen_col_urls:
                    seen_col_urls.add(img["image_url"])
                    col_images.append({
                        **img,
                        "caption": scene.get("title", kw),
                        "keyword": kw,
                    })
                    total_images += 1
            time.sleep(args.delay)

        col["moodboard_images"] = col_images

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"[Done] Saved {total_images} validated images to {args.output}")


if __name__ == "__main__":
    main()
