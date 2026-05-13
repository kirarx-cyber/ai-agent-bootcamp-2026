"""
Screen recorder + cursor automation.
Reads scenario.json, executes cursor actions via pyautogui,
records screen via ffmpeg gdigrab (Windows).

Usage:
    python record.py vscode_overview/scenario.json
"""

import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pyautogui

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0

ICONS_DIR = Path(__file__).parent / "icons"


def find_on_screen(target: str) -> tuple[int, int] | None:
    """Try to locate a saved icon on screen. Returns (x, y) or None."""
    icon_path = ICONS_DIR / f"{target}.png"
    if not icon_path.exists():
        return None
    try:
        loc = pyautogui.locateCenterOnScreen(str(icon_path), confidence=0.7)
        if loc:
            return loc.x, loc.y
    except Exception:
        pass
    return None


# --- Action handlers ---

def action_move_to(action: dict):
    target = action.get("target")
    duration = action.get("duration", 1.0)

    pos = find_on_screen(target) if target else None
    if pos:
        x, y = pos
        print(f"    [image] {target} → ({x}, {y})")
    else:
        x = action.get("x_approx", 960)
        y = action.get("y_approx", 540)
        if target:
            print(f"    [coords] {target} → ({x}, {y})")

    pyautogui.moveTo(x, y, duration=duration, tween=pyautogui.easeInOutQuad)


def action_click(action: dict):
    button = action.get("button", "left")
    pyautogui.click(button=button)


def action_double_click(action: dict):
    pyautogui.doubleClick()


def action_type(action: dict):
    text = action.get("text", "")
    delay = action.get("delay_per_char", 0.06)
    # Use clipboard paste for reliability with special chars
    import subprocess as sp
    sp.run("clip", input=text.encode("utf-16"), shell=True)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(delay * len(text))


def action_key(action: dict):
    keys = action.get("keys", [])
    if keys:
        pyautogui.hotkey(*keys)


def action_pause(action: dict):
    time.sleep(action.get("seconds", 1.0))


def action_scroll(action: dict):
    clicks = action.get("clicks", 3)
    direction = action.get("direction", "down")
    pyautogui.scroll(-clicks if direction == "down" else clicks)


def action_highlight_area(action: dict):
    """Trace the border of a rectangle to visually highlight it."""
    x = max(action.get("x", 50), 50)   # never go to 0,0
    y = max(action.get("y", 50), 50)
    w = action.get("width", 200)
    h = action.get("height", 200)
    dur = action.get("duration", 2.0) / 4
    pyautogui.moveTo(x, y, duration=0.2)
    pyautogui.moveTo(x + w, y, duration=dur)
    pyautogui.moveTo(x + w, y + h, duration=dur)
    pyautogui.moveTo(x, y + h, duration=dur)
    pyautogui.moveTo(x, y, duration=dur)


HANDLERS = {
    "move_to":       action_move_to,
    "click":         action_click,
    "double_click":  action_double_click,
    "type":          action_type,
    "key":           action_key,
    "pause":         action_pause,
    "scroll":        action_scroll,
    "highlight_area": action_highlight_area,
}


def execute_action(action: dict):
    t = action.get("action")
    handler = HANDLERS.get(t)
    if handler:
        handler(action)
    else:
        print(f"    [warn] Unknown action: {t}")


# --- Main recording logic ---

def start_recording(output_path: str, framerate: int = 30) -> subprocess.Popen:
    cmd = [
        "ffmpeg", "-y",
        "-f", "gdigrab",          # Windows screen capture
        "-framerate", str(framerate),
        "-draw_mouse", "1",        # include cursor in recording
        "-i", "desktop",
        "-vcodec", "libx264",
        "-preset", "ultrafast",
        "-pix_fmt", "yuv420p",
        output_path,
    ]
    return subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def stop_recording(proc: subprocess.Popen):
    try:
        proc.stdin.write(b"q")
        proc.stdin.flush()
        proc.wait(timeout=15)
    except Exception:
        proc.terminate()


def run_scenario(scenario_path: str):
    scenario_path = Path(scenario_path)
    output_dir = scenario_path.parent / "output"
    output_dir.mkdir(exist_ok=True)
    screen_path = str(output_dir / "screen.mp4")

    with open(scenario_path, encoding="utf-8") as f:
        scenario = json.load(f)

    title = scenario.get("meta", {}).get("title", scenario_path.stem)
    print(f"\n=== {title} ===")
    print(f"Output: {screen_path}")
    print("\nStarting in 3 seconds — switch to VS Code now...\n")
    time.sleep(3)

    proc = start_recording(screen_path)
    time.sleep(1.5)  # let ffmpeg initialise before moving cursor

    try:
        for step in scenario["steps"]:
            print(f"[{step['id']:02d}] {step['section']}  ({step['time_start']}s–{step['time_end']}s)")
            for action in step["cursor_actions"]:
                execute_action(action)
    finally:
        print("\nStopping recording...")
        stop_recording(proc)

    print(f"\nDone. Screen recording: {screen_path}")
    return screen_path


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "vscode_overview/scenario.json"
    run_scenario(path)
