"""
Captures VS Code icon screenshots for image-based automation.
Hover mouse over each element, press Enter — script saves a 60x60 crop.

Usage:
    python capture_icons.py
"""

import os
import pyautogui
from PIL import ImageGrab

ICONS_DIR = "icons"
os.makedirs(ICONS_DIR, exist_ok=True)

ELEMENTS = [
    ("explorer_icon",          "иконка Explorer (файлы) в Activity Bar"),
    ("search_icon",            "иконка Search (лупа) в Activity Bar"),
    ("source_control_icon",    "иконка Source Control (ветка) в Activity Bar"),
    ("extensions_icon",        "иконка Extensions (квадраты) в Activity Bar"),
    ("terminal_new_button",    "кнопка + новый терминал в панели терминала"),
]

CROP = 30  # половина размера кропа (итого 60x60)

print("=" * 50)
print("Наводи мышь на иконку → нажми Enter")
print("=" * 50)

for key, label in ELEMENTS:
    path = os.path.join(ICONS_DIR, f"{key}.png")
    input(f"\n  Наведи на: {label}\n  Enter > ")
    x, y = pyautogui.position()
    region = (x - CROP, y - CROP, x + CROP, y + CROP)
    img = ImageGrab.grab(bbox=region)
    img.save(path)
    print(f"  Сохранено: {path}  ({x}, {y})")

print("\nГотово! Иконки в папке icons/")
