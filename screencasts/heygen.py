"""
HeyGen API integration.
Extracts speech from scenario.json, sends to HeyGen, downloads avatar video.

Usage:
    python heygen.py vscode_overview/scenario.json
"""

import json
import os
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY   = os.getenv("HEYGEN_API_KEY")
AVATAR_ID = os.getenv("HEYGEN_AVATAR_ID")
VOICE_ID  = os.getenv("HEYGEN_VOICE_ID")
BASE_URL  = "https://api.heygen.com"


def _headers() -> dict:
    return {"X-Api-Key": API_KEY, "Content-Type": "application/json"}


def extract_speech(scenario_path: str) -> str:
    with open(scenario_path, encoding="utf-8") as f:
        scenario = json.load(f)
    parts = [step["speech"] for step in scenario["steps"] if step.get("speech")]
    return " ".join(parts)


def create_video(script: str, avatar_id: str = None, voice_id: str = None) -> str:
    """Submit video generation job, return video_id."""
    payload = {
        "video_inputs": [{
            "character": {
                "type": "avatar",
                "avatar_id": avatar_id or AVATAR_ID,
                "avatar_style": "normal",
            },
            "voice": {
                "type": "text",
                "input_text": script,
                "voice_id": voice_id or VOICE_ID,
                "speed": 1.0,
            },
        }],
        "dimension": {"width": 400, "height": 400},
        "aspect_ratio": "1:1",
    }

    resp = requests.post(f"{BASE_URL}/v2/video/generate", json=payload, headers=_headers())
    if not resp.ok:
        print(f"  HeyGen error {resp.status_code}: {resp.text}")
        resp.raise_for_status()
    video_id = resp.json()["data"]["video_id"]
    print(f"  Job created: {video_id}")
    return video_id


def wait_for_video(video_id: str, poll_interval: int = 15) -> str:
    """Poll until video is ready, return download URL."""
    print("  Waiting for render", end="", flush=True)
    while True:
        time.sleep(poll_interval)
        resp = requests.get(
            f"{BASE_URL}/v1/video_status.get",
            params={"video_id": video_id},
            headers=_headers(),
        )
        resp.raise_for_status()
        data = resp.json()["data"]
        status = data["status"]
        print(f"  [{status}]", end="", flush=True)

        if status == "completed":
            print()
            return data["video_url"]
        elif status == "failed":
            print()
            raise RuntimeError(f"HeyGen render failed: {data.get('error')}")


def download_video(url: str, output_path: str):
    print(f"  Downloading → {output_path}")
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    data = requests.get(url, timeout=120).content
    with open(output_path, "wb") as f:
        f.write(data)


def generate_avatar_video(scenario_path: str, output_path: str = None) -> str:
    scenario_path = Path(scenario_path)
    if output_path is None:
        output_path = str(scenario_path.parent / "output" / "avatar.mp4")

    print(f"\n=== HeyGen: generating avatar video ===")
    script = extract_speech(scenario_path)
    print(f"  Script: {len(script)} chars, ~{len(script.split())} words")

    video_id = create_video(script)
    url = wait_for_video(video_id)
    download_video(url, output_path)

    print(f"  Avatar video saved: {output_path}")
    return output_path


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "vscode_overview/scenario.json"
    generate_avatar_video(path)
