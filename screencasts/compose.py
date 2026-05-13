"""
Composites screen recording + avatar video into final output.
Avatar appears as a circle in the bottom-right corner.

Usage:
    python compose.py vscode_overview/scenario.json
    python compose.py --screen out/screen.mp4 --avatar out/avatar.mp4 --output out/final.mp4
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path


def compose(
    screen_path: str,
    avatar_path: str,
    output_path: str,
    avatar_size: int = 220,
    padding: int = 24,
):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    # Scale avatar, punch circular mask, overlay bottom-right
    circle_filter = (
        f"[1:v]scale={avatar_size}:{avatar_size},"
        f"format=yuva420p,"
        f"geq="
        f"lum='p(X,Y)':"
        f"cb='p(X,Y)':"
        f"cr='p(X,Y)':"
        f"a='if(lte(hypot(X-W/2\\,Y-H/2)\\,W/2)\\,255\\,0)'"
        f"[circle];"
        f"[0:v][circle]overlay="
        f"W-{avatar_size + padding}:H-{avatar_size + padding}:"
        f"shortest=1[out]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-i", screen_path,
        "-i", avatar_path,
        "-filter_complex", circle_filter,
        "-map", "[out]",
        "-map", "1:a?",          # audio from avatar (HeyGen voice)
        "-c:v", "libx264",
        "-preset", "slow",
        "-crf", "18",
        "-c:a", "aac",
        "-b:a", "192k",
        output_path,
    ]

    print(f"\n=== Compositing ===")
    print(f"  Screen : {screen_path}")
    print(f"  Avatar : {avatar_path}")
    print(f"  Output : {output_path}")

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("ffmpeg error:")
        print(result.stderr[-2000:])
        raise RuntimeError("Compositing failed")

    size_mb = Path(output_path).stat().st_size / 1_048_576
    print(f"  Done — {size_mb:.1f} MB")
    return output_path


def compose_from_scenario(scenario_path: str):
    base = Path(scenario_path).parent / "output"
    compose(
        screen_path=str(base / "screen.mp4"),
        avatar_path=str(base / "avatar.mp4"),
        output_path=str(base / "final.mp4"),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("scenario", nargs="?", default="vscode_overview/scenario.json")
    parser.add_argument("--screen")
    parser.add_argument("--avatar")
    parser.add_argument("--output")
    args = parser.parse_args()

    if args.screen and args.avatar and args.output:
        compose(args.screen, args.avatar, args.output)
    else:
        compose_from_scenario(args.scenario)
