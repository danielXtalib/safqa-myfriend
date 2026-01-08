"""
SAFQA - Fix products.image values in the current DB

Your current `products.image` column contains emoji placeholders (e.g. 📱, 🎮).
The frontend expects real filenames under `static/images/`.

This script remaps those emoji values to real filenames that exist locally.

Usage:
  python fix_product_images_db.py
"""

from __future__ import annotations

import os
import sqlite3


DB_PATH = os.path.join(os.path.dirname(__file__), "safqa.db")

# Map emoji placeholders -> local image filenames (must exist in static/images/)
EMOJI_TO_FILE = {
    "📱": "samsung_s24.jpg",
    "🎧": "airpods_pro.jpg",
    "🎮": "ps5.jpg",
    "⌚": "rolex.jpg",
    "📹": "canon_r6.jpg",
    "💻": "macbook_pro.jpg",
    "💪": "dumbbells.jpg",
    "💨": "lg_ac.jpg",
    "🪑": "italian_sofa.jpg",
    "🧺": "hitachi_fridge.jpg",
    "🧴": "mk_bag.jpg",
    "🪒": "airpods_pro.jpg",
    "🏠": "wardrobe.jpg",
    "🍳": "oak_table.jpg",
    "☕": "oak_table.jpg",
    "✨": "rolex.jpg",
    "🔌": "macbook_pro.jpg",
    "🚣": "smart_bike.jpg",
    "💇": "airpods_pro.jpg",
    "📺": "lg_ac.jpg",
}


def main() -> None:
    if not os.path.exists(DB_PATH):
        raise SystemExit(f"DB not found: {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)
    try:
        cur = conn.cursor()
        updated_total = 0
        for emoji, filename in EMOJI_TO_FILE.items():
            cur.execute("UPDATE products SET image = ? WHERE image = ?", (filename, emoji))
            updated_total += cur.rowcount
        conn.commit()

        print(f"[OK] Updated products.image for {updated_total} rows.")
        print("[OK] Now refresh your site (Ctrl+F5).")
    finally:
        conn.close()


if __name__ == "__main__":
    main()

