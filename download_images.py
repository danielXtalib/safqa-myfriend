"""
SAFQA - Product Image Downloader (Wikimedia Commons)

Downloads freely-licensed images from Wikimedia Commons via the MediaWiki API,
saves them into: static/images/

Also writes: static/images/ATTRIBUTION.md with source + license metadata.

Usage:
  python download_images.py
"""

from __future__ import annotations

import json
import os
import time
import urllib.parse
import urllib.request
from typing import Dict, List, Optional, Tuple


COMMONS_API = "https://commons.wikimedia.org/w/api.php"

# Prefer photos that are safe to reuse commercially with attribution.
ACCEPT_LICENSE_NAMES = {
    "cc-by-4.0",
    "cc-by-sa-4.0",
    "cc-by-3.0",
    "cc-by-sa-3.0",
    "cc0-1.0",
    "public domain",
}

# Map required filenames (from seed.py) to search queries.
IMAGE_QUERIES: Dict[str, str] = {
    "iphone15.jpg": "iPhone 15 Pro Max photo",
    "samsung_s24.jpg": "Samsung Galaxy S24 Ultra photo",
    "macbook_pro.jpg": "MacBook Pro 14 photo",
    "airpods_pro.jpg": "AirPods Pro 2 photo",
    "samsung_tv.jpg": "Samsung QLED TV 65 photo",
    "ps5.jpg": "PlayStation 5 console photo",
    "canon_r6.jpg": "Canon EOS R6 camera photo",
    "apple_watch_ultra.jpg": "Apple Watch Ultra 2 photo",
    "lg_ac.jpg": "LG split air conditioner photo",
    "samsung_washer.jpg": "Samsung washing machine front load photo",
    "hitachi_fridge.jpg": "Hitachi refrigerator photo",
    "dyson_v15.jpg": "Dyson V15 vacuum cleaner photo",
    "bosch_oven.jpg": "Bosch built-in oven photo",
    "kitchenaid.jpg": "KitchenAid stand mixer photo",
    "italian_sofa.jpg": "leather sofa photo",
    "oak_table.jpg": "oak dining table photo",
    "king_bed.jpg": "king size bed photo",
    "office_desk.jpg": "office desk photo",
    "wardrobe.jpg": "wardrobe closet photo",
    "treadmill.jpg": "treadmill photo",
    "smart_bike.jpg": "exercise bike photo",
    "dumbbells.jpg": "dumbbells photo",
    "yoga_mat.jpg": "yoga mat photo",
    "mk_bag.jpg": "handbag photo",
    "rayban.jpg": "Ray-Ban Aviator sunglasses photo",
    "rolex.jpg": "Rolex Datejust photo",
    "nike_air.jpg": "Nike Air Max photo",
}


def http_get_json(url: str) -> dict:
    for attempt in range(6):
        req = urllib.request.Request(
            url,
            headers={
                # Add contact hint to be polite with Wikimedia infra
                "User-Agent": "SAFQA/1.0 (image downloader; contact: local-dev) Python urllib",
                "Accept": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
            return json.loads(data.decode("utf-8"))
        except urllib.error.HTTPError as e:  # type: ignore[attr-defined]
            if e.code == 429:
                wait_s = min(30, 2 ** attempt)
                print(f"[RATE] API 429, waiting {wait_s}s then retrying...")
                time.sleep(wait_s)
                continue
            raise
    raise RuntimeError("Commons API rate-limited too long (429). Try again later.")


def http_download(url: str, out_path: str) -> None:
    for attempt in range(6):
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "SAFQA/1.0 (image downloader; contact: local-dev) Python urllib",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                content = resp.read()
            with open(out_path, "wb") as f:
                f.write(content)
            return
        except urllib.error.HTTPError as e:  # type: ignore[attr-defined]
            if e.code == 429:
                wait_s = min(60, 3 * (2 ** attempt))
                print(f"[RATE] Download 429, waiting {wait_s}s then retrying...")
                time.sleep(wait_s)
                continue
            raise
    raise RuntimeError("Download rate-limited too long (429). Try again later.")


def build_api_url(params: dict) -> str:
    qs = urllib.parse.urlencode(params)
    return f"{COMMONS_API}?{qs}"


def extract_license_name(extmeta: dict) -> str:
    # Commons often has LicenseShortName / License / UsageTerms
    for k in ("LicenseShortName", "License", "UsageTerms"):
        v = (extmeta.get(k) or {}).get("value")
        if not v:
            continue
        v_norm = v.strip().lower()
        # Normalize common variants
        if v_norm.startswith("cc by-sa"):
            return "cc-by-sa-4.0" if "4.0" in v_norm else "cc-by-sa-3.0"
        if v_norm.startswith("cc by"):
            return "cc-by-4.0" if "4.0" in v_norm else "cc-by-3.0"
        if "cc0" in v_norm:
            return "cc0-1.0"
        if "public domain" in v_norm:
            return "public domain"
        return v_norm
    return ""


def pick_image_for_query(query: str) -> Optional[Tuple[dict, dict]]:
    """
    Returns (page, imageinfo) for a suitable result, or None.
    """
    api_url = build_api_url(
        {
            "action": "query",
            "format": "json",
            "generator": "search",
            "gsrsearch": f"filetype:bitmap {query}",
            "gsrlimit": 8,
            "gsrnamespace": 6,  # File:
            "prop": "imageinfo",
            "iiprop": "url|extmetadata",
            "iiurlwidth": 1600,  # download a decent size thumbnail (usually JPEG)
        }
    )
    data = http_get_json(api_url)
    pages = (data.get("query") or {}).get("pages") or {}
    if not pages:
        return None

    # Iterate deterministic-ish by pageid
    for _, page in sorted(pages.items(), key=lambda kv: int(kv[0])):
        imageinfo_list = page.get("imageinfo") or []
        if not imageinfo_list:
            continue
        ii = imageinfo_list[0]
        extmeta = ii.get("extmetadata") or {}
        license_name = extract_license_name(extmeta)
        if license_name and license_name in ACCEPT_LICENSE_NAMES:
            return page, ii

    # If no acceptable license match, return first result anyway (but mark as unknown)
    page = next(iter(pages.values()))
    ii = (page.get("imageinfo") or [None])[0]
    if ii:
        return page, ii
    return None


def md_escape(s: str) -> str:
    return s.replace("|", "\\|")


def main() -> None:
    root = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(root, "static", "images")
    os.makedirs(out_dir, exist_ok=True)
    attribution_path = os.path.join(out_dir, "ATTRIBUTION.md")

    rows: List[str] = []
    rows.append("# SAFQA Image Attribution (Wikimedia Commons)\n")
    rows.append("This file is auto-generated by `download_images.py`.\n")
    rows.append("| Local file | Commons file page | Author | License | Source |\n")
    rows.append("|---|---|---|---|---|\n")

    total = len(IMAGE_QUERIES)
    done = 0

    for filename, query in IMAGE_QUERIES.items():
        done += 1
        out_path = os.path.join(out_dir, filename)
        if os.path.exists(out_path) and os.path.getsize(out_path) > 10_000:
            print(f"[SKIP] {filename} already exists ({done}/{total})")
            continue

        print(f"[FETCH] {filename} <- {query} ({done}/{total})")
        try:
            picked = pick_image_for_query(query)
            if not picked:
                print(f"[WARN] No results for: {query}")
                continue
            page, ii = picked

            # Prefer thumburl (usually jpg) to match our .jpg names
            img_url = ii.get("thumburl") or ii.get("url")
            if not img_url:
                print(f"[WARN] No URL for: {query}")
                continue

            http_download(img_url, out_path)

            extmeta = ii.get("extmetadata") or {}
            author = (extmeta.get("Artist") or {}).get("value") or ""
            license_name = extract_license_name(extmeta) or "unknown"
            src_url = ii.get("descriptionshorturl") or ii.get("descriptionurl") or ""

            # Commons file description page URL
            title = page.get("title") or ""
            file_page_url = ""
            if title.startswith("File:"):
                file_page_url = "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"))

            rows.append(
                f"| `{md_escape(filename)}` | {file_page_url} | {md_escape(author.strip())} | {md_escape(license_name)} | {md_escape(src_url)} |\n"
            )

            # Be polite to Wikimedia (avoid rate limiting)
            time.sleep(2.0)

        except Exception as e:
            print(f"[ERROR] {filename}: {e}")

    with open(attribution_path, "w", encoding="utf-8") as f:
        f.writelines(rows)

    print(f"[OK] Done. Attribution: {attribution_path}")


if __name__ == "__main__":
    main()

