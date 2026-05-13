import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("HEYGEN_API_KEY")
AVATAR_ID = os.getenv("HEYGEN_AVATAR_ID")
VOICE_ID = os.getenv("HEYGEN_VOICE_ID")

print(f"API_KEY : {API_KEY[:20]}...")
print(f"AVATAR_ID: {AVATAR_ID}")
print(f"VOICE_ID : {VOICE_ID}")

headers = {"X-Api-Key": API_KEY, "Content-Type": "application/json"}

# 1. Check account info
print("\n--- GET /v2/user/remaining_quota ---")
r = requests.get("https://api.heygen.com/v2/user/remaining_quota", headers=headers)
print(f"Status: {r.status_code}")
print(r.text[:500])

# 2. List avatars to verify avatar_id exists
print("\n--- GET /v2/avatars ---")
r = requests.get("https://api.heygen.com/v2/avatars", headers=headers)
print(f"Status: {r.status_code}")
print(r.text[:500])

# 3. Minimal video generate
print("\n--- POST /v2/video/generate ---")
payload = {
    "video_inputs": [{
        "character": {
            "type": "avatar",
            "avatar_id": AVATAR_ID,
            "avatar_style": "normal",
        },
        "voice": {
            "type": "text",
            "input_text": "Тест. Привет!",
            "voice_id": VOICE_ID,
        },
    }],
    "dimension": {"width": 400, "height": 400},
}
r = requests.post("https://api.heygen.com/v2/video/generate", json=payload, headers=headers)
print(f"Status: {r.status_code}")
print(r.text[:1000])
