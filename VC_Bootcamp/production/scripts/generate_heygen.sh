#!/bin/bash
# Generate video via HeyGen API v2
# Usage: ./generate_heygen.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/../.env.local" 2>/dev/null || source "$SCRIPT_DIR/../../.env.local"

# === CONFIG ===
AVATAR_ID="5a075421b5c544f98cc3ffdbb487cff5"
VOICE_ID="045fe2235d524511af2795b7b35ad2d2"
WIDTH=1920
HEIGHT=1080
SPEED=0.95
OUTPUT_DIR="$SCRIPT_DIR/../output"

TITLE="T06 Extended Thinking"
TEXT="В Claude есть один режим, который повышает качество ответа в два-три раза. Называется Extended Thinking. Когда вы его включаете, Claude не отвечает сразу — он сначала думает. Разбирает задачу, рассматривает варианты, и только потом пишет ответ. Это как разница между ответить на ходу и сесть, подумать, и дать взвешенный ответ. Включается одной кнопкой в настройках модели. Попробуйте на сложной задаче — разница будет сразу видна."

# === GENERATE ===
echo "Generating: $TITLE"

RESP=$(curl -s -X POST "https://api.heygen.com/v2/video/generate" \
  -H "X-Api-Key: $HEYGEN_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d "$(cat <<JSONEOF
{
  "title": "$TITLE",
  "dimension": {"width": $WIDTH, "height": $HEIGHT},
  "video_inputs": [{
    "character": {
      "type": "avatar",
      "avatar_id": "$AVATAR_ID",
      "avatar_style": "normal",
      "scale": 1.0
    },
    "voice": {
      "type": "text",
      "voice_id": "$VOICE_ID",
      "input_text": "$TEXT",
      "speed": $SPEED
    },
    "background": {
      "type": "color",
      "value": "#0f172a"
    }
  }]
}
JSONEOF
)")

VIDEO_ID=$(echo "$RESP" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('data',{}).get('video_id',''))")
ERROR=$(echo "$RESP" | python3 -c "import json,sys; d=json.load(sys.stdin); e=d.get('error'); print(e if e else '')")

if [ -z "$VIDEO_ID" ] || [ -n "$ERROR" ]; then
  echo "ERROR: $ERROR"
  echo "$RESP" | python3 -m json.tool
  exit 1
fi

echo "Video ID: $VIDEO_ID"

# === POLL ===
echo "Polling for completion..."
for i in $(seq 1 120); do
  RESP=$(curl -s "https://api.heygen.com/v1/video_status.get?video_id=$VIDEO_ID" \
    -H "X-Api-Key: $HEYGEN_API_TOKEN")
  STATUS=$(echo "$RESP" | python3 -c "import json,sys; print(json.load(sys.stdin).get('data',{}).get('status','unknown'))")

  if [ "$STATUS" = "completed" ]; then
    VIDEO_URL=$(echo "$RESP" | python3 -c "import json,sys; print(json.load(sys.stdin)['data']['video_url'])")
    OUTFILE="$OUTPUT_DIR/$(echo "$TITLE" | tr ' ' '_').mp4"
    curl -s -L "$VIDEO_URL" -o "$OUTFILE"
    echo "Saved: $OUTFILE"
    ls -lh "$OUTFILE"
    exit 0
  elif [ "$STATUS" = "failed" ]; then
    echo "FAILED:"
    echo "$RESP" | python3 -m json.tool
    exit 1
  fi

  printf "\r  [%d] %s..." "$i" "$STATUS"
  sleep 5
done

echo "Timeout after 10 minutes"
exit 1
