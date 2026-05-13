#!/usr/bin/env python3
"""make_overlay.py — генерирует PNG 1080×1920 с текстом для intro/outro overlay.

Usage:
    python3 make_overlay.py <output.png> <bg_hex> <fg_hex> <main_text> <sub_text>

Example:
    python3 make_overlay.py intro.png 0f172a ffffff "Auto Memory" "Фича Claude"
"""
import sys
from PIL import Image, ImageDraw, ImageFont

if len(sys.argv) < 6:
    print(__doc__); sys.exit(1)

out_path, bg_hex, fg_hex, main_text, sub_text = sys.argv[1:6]
W, H = 1080, 1920

img = Image.new("RGB", (W, H), f"#{bg_hex}")
draw = ImageDraw.Draw(img)

# Подбираем шрифт: macOS системный
font_paths = [
    "/System/Library/Fonts/Supplemental/Helvetica.ttc",
    "/System/Library/Fonts/Helvetica.ttc",
    "/Library/Fonts/Arial.ttf",
    "/System/Library/Fonts/Avenir.ttc",
]


def load_font(size, bold=False):
    for p in font_paths:
        try:
            return ImageFont.truetype(p, size, index=1 if bold else 0)
        except Exception:
            continue
    return ImageFont.load_default()


main_font = load_font(160, bold=True)
sub_font = load_font(50)


def centered_text(text, font, y, color):
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    draw.text(((W - text_w) // 2, y), text, fill=color, font=font)


# Main text — center vertically, slightly above middle
centered_text(main_text, main_font, H // 2 - 200, f"#{fg_hex}")
# Sub text — under main
centered_text(sub_text, sub_font, H // 2 + 50, f"#{fg_hex}99")  # 60% opacity

img.save(out_path, "PNG")
print(f"✓ Saved {out_path}")
