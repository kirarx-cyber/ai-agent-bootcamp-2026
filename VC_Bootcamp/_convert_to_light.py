#!/usr/bin/env python3
"""Convert dark-theme HTML files to light theme by replacing colors carefully."""
import re
import sys
from pathlib import Path

# Color mapping rules applied in ORDER. Borders matched first to avoid clobbering.
# Format: (regex_pattern, replacement, description)

# Phase 1: Border-context replacements (most specific first)
BORDER_RULES = [
    # border: ... #color → matches `border-...: NNpx solid #color` and similar
    (r'(border[\w-]*\s*:\s*[^;{]*?)#1e293b', r'\1#e2e8f0'),
    (r'(border[\w-]*\s*:\s*[^;{]*?)#334155', r'\1#cbd5e1'),
    (r'(border[\w-]*\s*:\s*[^;{]*?)#475569', r'\1#cbd5e1'),
    (r'(border[\w-]*\s*:\s*[^;{]*?)#1a2236', r'\1#e2e8f0'),
    (r'(border[\w-]*\s*:\s*[^;{]*?)#131a27', r'\1#e2e8f0'),
    (r'(border[\w-]*\s*:\s*[^;{]*?)#0f1117', r'\1#cbd5e1'),
    (r'(border-color\s*:\s*[^;{]*?)#1e293b', r'\1#e2e8f0'),
]

# Phase 2: Gradient transformations (preserve gradients, lighten)
GRADIENT_RULES = [
    # Dark gradient → light gradient with same intent
    (r'linear-gradient\(135deg,\s*#1e1b4b\s*0%,\s*#1e293b\s*100%\)',
     'linear-gradient(135deg, #f5f3ff 0%, #ffffff 100%)'),
    (r'linear-gradient\(135deg,\s*#312e81\s*0%,\s*#1e1b4b\s*100%\)',
     'linear-gradient(135deg, #ede9fe 0%, #f5f3ff 100%)'),
    (r'linear-gradient\(135deg,\s*#1e1b4b\s*0%,\s*#14532d33\s*100%\)',
     'linear-gradient(135deg, #f5f3ff 0%, #f0fdf4 100%)'),
    (r'linear-gradient\(135deg,\s*#14532d22\s*0%,\s*#1e293b\s*100%\)',
     'linear-gradient(135deg, #f0fdf4 0%, #ffffff 100%)'),
    (r'linear-gradient\(135deg,\s*#818cf8\s*0%,\s*#4338ca\s*100%\)',
     'linear-gradient(135deg, #6366f1 0%, #4338ca 100%)'),
    (r'linear-gradient\(90deg,\s*#312e81aa\s*0%,\s*#422006aa\s*100%\)',
     'linear-gradient(90deg, #c7d2fe 0%, #fde68a 100%)'),
    (r'linear-gradient\(90deg,\s*#422006aa\s*0%,\s*#14532daa\s*100%\)',
     'linear-gradient(90deg, #fde68a 0%, #bbf7d0 100%)'),
]

# Phase 3: Background-context replacements
BG_RULES = [
    # Body / page
    (r'background\s*:\s*#0f1117', 'background: #f8fafc'),
    # Cards (darker shade in dark theme)
    (r'background\s*:\s*#131a27', 'background: #f1f5f9'),
    # Cards (mid shade) → white in light theme
    (r'background\s*:\s*#1e293b', 'background: #ffffff'),
    # Subtle alt
    (r'background\s*:\s*#1a2236', 'background: #f8fafc'),
    # Hover
    (r'background\s*:\s*#243042', 'background: #e0e7ff'),
    # Deep-purple accent → light purple
    (r'background\s*:\s*#312e81([^aa])', r'background: #ede9fe\1'),
    (r'background\s*:\s*#312e81$', 'background: #ede9fe'),
    (r'background\s*:\s*#312e81;', 'background: #ede9fe;'),
    # Cell tints with alpha
    (r'background\s*:\s*#312e81aa', 'background: #c7d2fe'),
    # Yellow/orange dark bg → light
    (r'background\s*:\s*#422006', 'background: #fef3c7'),
    (r'background\s*:\s*#422006aa', 'background: #fde68a'),
    # Green dark bg → light
    (r'background\s*:\s*#14532d', 'background: #dcfce7'),
    (r'background\s*:\s*#14532daa', 'background: #bbf7d0'),
    (r'background\s*:\s*#14532d33', 'background: #f0fdf4'),
    (r'background\s*:\s*#14532d22', 'background: #f0fdf4'),
    # Red dark bg → light
    (r'background\s*:\s*#450a0a', 'background: #fee2e2'),
    # Deep purple bg → very light
    (r'background\s*:\s*#1e1b4b', 'background: #f5f3ff'),
    # Top bar (dark) → light gray-white
    (r'background\s*:\s*#0a0d14', 'background: #ffffff'),
    # rgba dark
    (r'background\s*:\s*rgba\(15,\s*17,\s*23,\s*0\.5\)', 'background: rgba(255, 255, 255, 0.7)'),
]

# Phase 4: Text colors (used in `color:` declarations and box-shadow etc.)
TEXT_RULES = [
    # Main text white → near-black
    (r'color\s*:\s*#f8fafc', 'color: #0f172a'),
    (r'color\s*:\s*#e2e8f0', 'color: #1e293b'),
    (r'color\s*:\s*#e0e7ff', 'color: #3730a3'),
    (r'color\s*:\s*#cbd5e1', 'color: #334155'),
    (r'color\s*:\s*#94a3b8', 'color: #64748b'),
    (r'color\s*:\s*#64748b', 'color: #94a3b8'),
    (r'color\s*:\s*#475569', 'color: #94a3b8'),
    # Accent text colors (purple) — keep saturation but make readable on light
    (r'color\s*:\s*#a5b4fc', 'color: #4f46e5'),
    (r'color\s*:\s*#c7d2fe', 'color: #4338ca'),
    (r'color\s*:\s*#818cf8', 'color: #4f46e5'),
    # Yellow accents
    (r'color\s*:\s*#fbbf24', 'color: #b45309'),
    (r'color\s*:\s*#fcd34d', 'color: #b45309'),
    (r'color\s*:\s*#fde68a', 'color: #b45309'),
    (r'color\s*:\s*#f59e0b', 'color: #d97706'),
    (r'color\s*:\s*#fb923c', 'color: #ea580c'),
    # Green accents
    (r'color\s*:\s*#86efac', 'color: #15803d'),
    (r'color\s*:\s*#22c55e', 'color: #15803d'),
    # Red accents
    (r'color\s*:\s*#f87171', 'color: #b91c1c'),
    (r'color\s*:\s*#ef4444', 'color: #b91c1c'),
    # Pink/magenta
    (r'color\s*:\s*#ec4899', 'color: #be185d'),
    # Purple bright (special)
    (r'color\s*:\s*#a855f7', 'color: #7e22ce'),
    (r'color\s*:\s*#c084fc', 'color: #7e22ce'),
]

ALL_RULES = BORDER_RULES + GRADIENT_RULES + BG_RULES + TEXT_RULES


def convert(text: str) -> str:
    for pattern, repl in ALL_RULES:
        text = re.sub(pattern, repl, text)
    return text


if __name__ == '__main__':
    files = sys.argv[1:] if len(sys.argv) > 1 else []
    for f in files:
        p = Path(f)
        if not p.exists():
            print(f'Skip: {f} not found')
            continue
        original = p.read_text()
        converted = convert(original)
        p.write_text(converted)
        diff_count = sum(1 for a, b in zip(original, converted) if a != b)
        print(f'Converted: {f} ({diff_count} chars changed)')
