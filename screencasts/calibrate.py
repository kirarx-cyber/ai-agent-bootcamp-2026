"""
Auto-detects VS Code element coordinates based on window position.
VS Code layout is fixed, so we calculate from window bounds.

Usage:
    python calibrate.py
    python calibrate.py --apply   # writes coords back into scenario.json
"""

import argparse
import json
import subprocess
from pathlib import Path


def get_vscode_window():
    """Return (left, top, width, height) of the VS Code window."""
    script = """
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class Win32 {
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT rect);
    [DllImport("user32.dll")] public static extern IntPtr FindWindow(string cls, string title);
    public struct RECT { public int Left, Top, Right, Bottom; }
}
"@
$procs = Get-Process | Where-Object {
    $_.MainWindowHandle -ne 0 -and (
        $_.MainWindowTitle -like "*Visual Studio Code*" -or
        $_.ProcessName -eq "Code"
    )
}
foreach ($p in $procs) {
    $rect = New-Object Win32+RECT
    [Win32]::GetWindowRect($p.MainWindowHandle, [ref]$rect) | Out-Null
    if ($rect.Right -gt $rect.Left -and $rect.Bottom -gt $rect.Top) {
        Write-Output "$($rect.Left),$($rect.Top),$($rect.Right),$($rect.Bottom)"
        break
    }
}
"""
    result = subprocess.run(
        ["powershell", "-Command", script],
        capture_output=True, text=True
    )
    line = result.stdout.strip().split("\n")[-1].strip()
    if not line or "," not in line:
        raise RuntimeError("VS Code window not found. Make sure VS Code is open.")
    left, top, right, bottom = map(int, line.split(","))
    return left, top, right - left, bottom - top


def calculate_coords(left, top, width, height) -> dict:
    """
    VS Code layout constants (relative to window):
      - Activity Bar: 48px wide on the left
      - Side Bar: ~300px wide, starts after Activity Bar
      - Title Bar: ~30px tall at top
      - Status Bar: ~22px tall at bottom
      - Tab Bar: ~35px tall below title bar
    """
    ab_x = left + 24          # Activity Bar center x
    ab_icon_start_y = top + 52 # first icon center y
    ab_icon_gap = 48           # gap between icons

    sb_x = left + 170          # Side Bar center x
    editor_x = left + int(width * 0.6)
    editor_y = top + int(height * 0.5)
    terminal_y = top + int(height * 0.78)
    tab_y = top + 48

    coords = {
        # Activity Bar icons
        "explorer_icon":       {"x": ab_x, "y": ab_icon_start_y},
        "search_icon":         {"x": ab_x, "y": ab_icon_start_y + ab_icon_gap},
        "source_control_icon": {"x": ab_x, "y": ab_icon_start_y + ab_icon_gap * 2},
        "extensions_icon":     {"x": ab_x, "y": ab_icon_start_y + ab_icon_gap * 3},

        # Side Bar elements
        "side_bar":            {"x": sb_x,         "y": top + int(height * 0.4)},
        "first_folder":        {"x": left + 160,   "y": top + 110},
        "first_file":          {"x": left + 170,   "y": top + 135},
        "new_file_icon":       {"x": left + 270,   "y": top + 43},
        "search_input":        {"x": sb_x,         "y": top + 65},
        "search_results":      {"x": sb_x,         "y": top + 180},
        "replace_toggle":      {"x": left + 55,    "y": top + 85},
        "changed_files_list":  {"x": sb_x,         "y": top + 180},
        "stage_button":        {"x": left + 280,   "y": top + 180},
        "commit_message_input":{"x": sb_x,         "y": top + 75},
        "extensions_search":   {"x": sb_x,         "y": top + 53},
        "first_extension_result": {"x": sb_x,      "y": top + 130},

        # Editor
        "editor_center":       {"x": editor_x,     "y": editor_y},
        "editor_tab":          {"x": left + int(width * 0.45), "y": tab_y},
        "left_editor":         {"x": left + int(width * 0.35), "y": editor_y},
        "right_editor":        {"x": left + int(width * 0.7),  "y": editor_y},

        # Terminal / Panel
        "panel_bottom":        {"x": editor_x,     "y": terminal_y},
        "terminal_panel":      {"x": editor_x,     "y": terminal_y + 30},
        "new_terminal_button": {"x": left + int(width * 0.85), "y": terminal_y - 15},

        # Status Bar
        "status_bar":          {"x": left + int(width * 0.5), "y": top + height - 11},

        # Generic
        "activity_bar":        {"x": ab_x,         "y": top + int(height * 0.4)},
        "center_screen":       {"x": left + width // 2, "y": top + height // 2},
    }
    return coords


def apply_to_scenario(coords: dict, scenario_path: str):
    with open(scenario_path, encoding="utf-8") as f:
        scenario = json.load(f)

    updated = 0
    for step in scenario["steps"]:
        for action in step["cursor_actions"]:
            target = action.get("target")
            if target and target in coords:
                action["x_approx"] = coords[target]["x"]
                action["y_approx"] = coords[target]["y"]
                updated += 1

    with open(scenario_path, "w", encoding="utf-8") as f:
        json.dump(scenario, f, ensure_ascii=False, indent=2)

    print(f"  Updated {updated} actions in {scenario_path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="Write coords into scenario.json")
    parser.add_argument("--scenario", default="vscode_overview/scenario.json")
    args = parser.parse_args()

    print("Detecting VS Code window...")
    left, top, width, height = get_vscode_window()
    print(f"  Window: left={left} top={top} size={width}x{height}")

    coords = calculate_coords(left, top, width, height)

    print("\nCalculated coordinates:")
    for name, xy in coords.items():
        print(f"  {name:<30} x={xy['x']:4d}  y={xy['y']:4d}")

    if args.apply:
        print(f"\nApplying to {args.scenario}...")
        apply_to_scenario(coords, args.scenario)
        print("Done.")
    else:
        print("\nRun with --apply to write these into scenario.json")


if __name__ == "__main__":
    main()
