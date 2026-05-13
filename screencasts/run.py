"""
Full pipeline: record screen → generate avatar → composite final video.

Usage:
    python run.py vscode_overview/scenario.json

Flags:
    --skip-record    use existing output/screen.mp4
    --skip-heygen    use existing output/avatar.mp4
    --skip-compose   stop after generating both source videos
"""

import argparse
import sys
from pathlib import Path

from record import run_scenario
from heygen import generate_avatar_video
from compose import compose_from_scenario


def main():
    parser = argparse.ArgumentParser(description="Screencast pipeline")
    parser.add_argument("scenario", help="Path to scenario.json")
    parser.add_argument("--skip-record",  action="store_true")
    parser.add_argument("--skip-heygen",  action="store_true")
    parser.add_argument("--skip-compose", action="store_true")
    args = parser.parse_args()

    scenario = args.scenario
    output_dir = Path(scenario).parent / "output"

    if not args.skip_record:
        run_scenario(scenario)
    else:
        print("[skip] Screen recording")

    if not args.skip_heygen:
        generate_avatar_video(scenario)
    else:
        print("[skip] HeyGen avatar")

    if not args.skip_compose:
        compose_from_scenario(scenario)
    else:
        print("[skip] Compositing")

    final = output_dir / "final.mp4"
    if final.exists():
        print(f"\n✓ Final video ready: {final}")


if __name__ == "__main__":
    main()
