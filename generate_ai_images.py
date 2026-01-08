"""
SAFQA - Local AI-style product image generator

Generates premium-looking, brand-consistent JPG images locally using Pillow.
This avoids external APIs and guarantees every product renders with a real image file.

What it does:
- Reads products from safqa.db
- Generates static/images/product_<id>.jpg for each product
- Updates products.image in DB to match the generated filename

Run:
  python generate_ai_images.py
"""

from __future__ import annotations

import os
import random
import sqlite3
from dataclasses import dataclass
from typing import Tuple

from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(ROOT, "safqa.db")
OUT_DIR = os.path.join(ROOT, "static", "images")


# Brand palette
BG1 = (0x07, 0x0B, 0x1A)
BG2 = (0x0B, 0x12, 0x29)
PRIMARY = (0x00, 0xE5, 0xFF)
SECONDARY = (0x18, 0xF0, 0xC8)
AURORA = (0x7C, 0x3A, 0xED)
GOLD = (0xF5, 0xC5, 0x42)
TEXT = (0xEA, 0xF2, 0xFF)
MUTED = (0x6F, 0x82, 0xA8)


@dataclass
class Style:
    bg_a: Tuple[int, int, int]
    bg_b: Tuple[int, int, int]
    blob_1: Tuple[int, int, int]
    blob_2: Tuple[int, int, int]
    blob_3: Tuple[int, int, int]
    accent: Tuple[int, int, int]


# keep short; randomize per product for variety
STYLES = [
    Style(BG1, BG2, PRIMARY, SECONDARY, AURORA, GOLD),
    Style(BG2, BG1, SECONDARY, PRIMARY, AURORA, GOLD),
    Style(BG1, BG2, AURORA, PRIMARY, SECONDARY, GOLD),
]


def clamp(v: int) -> int:
    return max(0, min(255, v))


def lerp(a: int, b: int, t: float) -> int:
    return int(a + (b - a) * t)


def lerp_rgb(a: Tuple[int, int, int], b: Tuple[int, int, int], t: float) -> Tuple[int, int, int]:
    return (lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t))


def radial_blob(w: int, h: int, color: Tuple[int, int, int], cx: int, cy: int, r: int, alpha: int) -> Image.Image:
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*color, alpha))
    return img.filter(ImageFilter.GaussianBlur(radius=int(r * 0.45)))


def add_noise(base: Image.Image, amount: int = 18) -> Image.Image:
    w, h = base.size
    noise = Image.new("L", (w, h))
    px = noise.load()
    for y in range(h):
        for x in range(w):
            px[x, y] = random.randint(0, 255)
    noise = noise.filter(ImageFilter.GaussianBlur(0.7))
    noise_rgb = Image.merge("RGB", (noise, noise, noise)).convert("RGBA")
    # blend as very subtle film grain
    return Image.blend(base.convert("RGBA"), noise_rgb, amount / 255.0)


def get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    # Try common fonts (Windows/DejaVu); fall back to default.
    candidates = [
        os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts", "arial.ttf"),
        os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts", "seguiemj.ttf"),
        os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts", "segoeui.ttf"),
        os.path.join(ROOT, "static", "vendor", "fonts", "Outfit-Regular.ttf"),
    ]
    for p in candidates:
        if p and os.path.exists(p):
            try:
                return ImageFont.truetype(p, size=size)
            except Exception:
                pass
    return ImageFont.load_default()


def draw_silhouette(draw: ImageDraw.ImageDraw, category: str, w: int, h: int, color: Tuple[int, int, int]) -> None:
    # Abstract “AI-style” silhouette per category to look like a product photo at a glance.
    cx, cy = w // 2, h // 2 + 20
    c = (*color, 130)
    stroke = (*color, 180)

    if "هاتف" in category or "إلكترونيات" in category or "📱" in category:
        # phone slab
        rw, rh = int(w * 0.22), int(h * 0.46)
        x0, y0 = cx - rw, cy - rh
        x1, y1 = cx + rw, cy + rh
        draw.rounded_rectangle((x0, y0, x1, y1), radius=26, fill=c, outline=stroke, width=4)
        draw.rounded_rectangle((x0 + 14, y0 + 22, x1 - 14, y1 - 40), radius=18, outline=stroke, width=2)
    elif "ساعة" in category or "⌚" in category:
        r = int(min(w, h) * 0.16)
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c, outline=stroke, width=4)
        draw.rounded_rectangle((cx - 18, cy + r, cx + 18, cy + r + 90), radius=14, fill=c, outline=stroke, width=3)
        draw.rounded_rectangle((cx - 18, cy - r - 90, cx + 18, cy - r), radius=14, fill=c, outline=stroke, width=3)
    elif "ألعاب" in category or "🎮" in category:
        # controller shape
        rw, rh = int(w * 0.28), int(h * 0.14)
        draw.rounded_rectangle((cx - rw, cy - rh, cx + rw, cy + rh), radius=60, fill=c, outline=stroke, width=4)
        draw.ellipse((cx - 110, cy - 12, cx - 70, cy + 28), fill=(*TEXT, 70))
        draw.ellipse((cx + 70, cy - 12, cx + 110, cy + 28), fill=(*TEXT, 70))
    elif "مطبخ" in category or "☕" in category or "🍳" in category:
        rw, rh = int(w * 0.18), int(h * 0.26)
        draw.rounded_rectangle((cx - rw, cy - rh, cx + rw, cy + rh), radius=40, fill=c, outline=stroke, width=4)
        draw.arc((cx + rw - 30, cy - 30, cx + rw + 40, cy + 40), start=300, end=60, fill=stroke, width=6)
    else:
        # generic premium box
        rw, rh = int(w * 0.26), int(h * 0.34)
        draw.rounded_rectangle((cx - rw, cy - rh, cx + rw, cy + rh), radius=32, fill=c, outline=stroke, width=4)
        draw.line((cx - rw + 25, cy - rh + 40, cx + rw - 25, cy - rh + 40), fill=stroke, width=3)


def generate_image(product_name: str, category: str, out_path: str, seed: int) -> None:
    random.seed(seed)
    w, h = 1400, 900
    style = random.choice(STYLES)

    # Base gradient background
    base = Image.new("RGB", (w, h), style.bg_a)
    for y in range(h):
        t = y / (h - 1)
        col = lerp_rgb(style.bg_a, style.bg_b, t)
        ImageDraw.Draw(base).line((0, y, w, y), fill=col)
    base = base.convert("RGBA")

    # Aurora blobs
    blobs = [
        radial_blob(w, h, style.blob_1, int(w * 0.25), int(h * 0.25), int(w * 0.22), 120),
        radial_blob(w, h, style.blob_2, int(w * 0.70), int(h * 0.30), int(w * 0.20), 110),
        radial_blob(w, h, style.blob_3, int(w * 0.55), int(h * 0.72), int(w * 0.18), 90),
    ]
    for b in blobs:
        base = Image.alpha_composite(base, b)

    # Subtle vignette
    vign = Image.new("L", (w, h), 0)
    dv = ImageDraw.Draw(vign)
    dv.ellipse((-w * 0.2, -h * 0.15, w * 1.2, h * 1.15), fill=255)
    vign = vign.filter(ImageFilter.GaussianBlur(80))
    vign = Image.eval(vign, lambda p: clamp(int(p * 0.9)))
    base = Image.composite(base, Image.new("RGBA", (w, h), (*BG1, 255)), vign)

    # Foreground glass card
    fg = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(fg)
    card = (90, 120, w - 90, h - 120)
    d.rounded_rectangle(card, radius=42, fill=(0x0E, 0x17, 0x33, 140), outline=(0x1C, 0x2A, 0x52, 180), width=3)

    # Product silhouette
    draw_silhouette(d, category, w, h, style.accent)

    # Top-left badge
    badge = (120, 150, 340, 210)
    d.rounded_rectangle(badge, radius=24, fill=(*PRIMARY, 35), outline=(*PRIMARY, 110), width=2)
    font_sm = get_font(26)
    d.text((140, 163), "SAFQA", fill=(*TEXT, 220), font=font_sm)

    # Title (bottom)
    title = product_name.strip()
    font_title = get_font(40)
    font_sub = get_font(24)

    # Drop-shadow text
    tx, ty = 140, h - 220
    d.text((tx + 2, ty + 2), title, fill=(0, 0, 0, 140), font=font_title)
    d.text((tx, ty), title, fill=(*TEXT, 235), font=font_title)
    d.text((tx, ty + 58), category, fill=(*MUTED, 220), font=font_sub)

    # Accents line
    d.line((140, h - 260, w - 140, h - 260), fill=(*GOLD, 120), width=3)

    base = Image.alpha_composite(base, fg)
    base = add_noise(base, amount=14)

    # Final mild sharpen
    final = base.convert("RGB").filter(ImageFilter.UnsharpMask(radius=2, percent=140, threshold=3))
    final.save(out_path, "JPEG", quality=92, optimize=True, progressive=True)


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    if not os.path.exists(DB_PATH):
        raise SystemExit(f"DB not found: {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute("SELECT id, name, category FROM products ORDER BY id").fetchall()
        cur = conn.cursor()
        for r in rows:
            pid = int(r["id"])
            name = str(r["name"])
            category = str(r["category"] or "")
            filename = f"product_{pid}.jpg"
            out_path = os.path.join(OUT_DIR, filename)
            generate_image(name, category, out_path, seed=pid * 9973)
            cur.execute("UPDATE products SET image = ? WHERE id = ?", (filename, pid))
        conn.commit()
        print(f"[OK] Generated {len(rows)} images into {OUT_DIR}")
        print("[OK] Updated DB products.image to product_<id>.jpg")
        print("[OK] Refresh the site (Ctrl+F5) to see them everywhere.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()

