#!/bin/bash
# test_heygen.sh — Тест HeyGen API: генерируем 30-сек avatar-видео
# Шаг 1: ElevenLabs генерирует mp3 с нашим голосом
# Шаг 2: Загружаем mp3 в HeyGen
# Шаг 3: HeyGen генерирует avatar-видео с lip-sync на наш голос
# Шаг 4: Скачиваем результат

set -e

ENV_FILE="$(cd "$(dirname "$0")/../.." && pwd)/.env.local"
if [ -f "$ENV_FILE" ]; then set -a; source "$ENV_FILE"; set +a; fi
: "${ELEVENLABS_API_KEY:=$ELEVENLABS_API}"

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUTPUT="$ROOT/output"
mkdir -p "$OUTPUT"

# ─── Config ──────────────────────────────────────────────────────────────────
AVATAR_ID="Josh_lite3_20230714"  # standard male, casual look
TEST_TEXT="Привет! Сегодня покажу одну функцию Claude, про которую многие не знают. Это Auto Memory — память Claude между сессиями. Раньше приходилось каждый раз заново объяснять кто ты и чем занимаешься. Теперь не надо."

# ─── 1. Generate voice via ElevenLabs ────────────────────────────────────────
VOICE_MP3="$OUTPUT/heygen_test_voice.mp3"
echo "→ [1/4] ElevenLabs voice..."
curl -s -X POST "https://api.elevenlabs.io/v1/text-to-speech/${ELEVENLABS_VOICE_ID}" \
     -H "xi-api-key: ${ELEVENLABS_API_KEY}" -H "Content-Type: application/json" \
     -d "$(jq -n --arg t "$TEST_TEXT" '{text:$t, model_id:"eleven_multilingual_v2", voice_settings:{stability:0.5, similarity_boost:0.75}}')" \
     --output "$VOICE_MP3"

if ! file "$VOICE_MP3" | grep -qi audio; then
  echo "  ⚠ ElevenLabs fail (VPN?)"; head -c 200 "$VOICE_MP3"; exit 1
fi
echo "  ✓ voice: $(du -h "$VOICE_MP3" | cut -f1)"

# ─── 2. Upload audio to HeyGen ──────────────────────────────────────────────
echo "→ [2/4] Загружаю audio в HeyGen..."
UPLOAD_RESP=$(curl -s -X POST "https://api.heygen.com/v2/video/upload" \
  -H "X-Api-Key: $HEYGEN_API_TOKEN" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@$VOICE_MP3")

AUDIO_URL=$(echo "$UPLOAD_RESP" | jq -r '.data.url // empty')
if [ -z "$AUDIO_URL" ]; then
  echo "  ⚠ Upload fail:"
  echo "$UPLOAD_RESP" | jq .
  exit 1
fi
echo "  ✓ uploaded: ${AUDIO_URL:0:60}..."

# ─── 3. Generate avatar video ───────────────────────────────────────────────
echo "→ [3/4] Генерирую avatar-видео (может занять 1-3 мин)..."
GEN_RESP=$(curl -s -X POST "https://api.heygen.com/v2/video/generate" \
  -H "X-Api-Key: $HEYGEN_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d "$(jq -n \
    --arg avatar "$AVATAR_ID" \
    --arg audio "$AUDIO_URL" \
    '{
      video_inputs: [{
        character: {
          type: "avatar",
          avatar_id: $avatar,
          avatar_style: "normal"
        },
        voice: {
          type: "audio",
          audio_url: $audio
        }
      }],
      dimension: {width: 1080, height: 1920}
    }')")

VIDEO_ID=$(echo "$GEN_RESP" | jq -r '.data.video_id // empty')
if [ -z "$VIDEO_ID" ]; then
  echo "  ⚠ Generate fail:"
  echo "$GEN_RESP" | jq .
  exit 1
fi
echo "  ✓ video_id: $VIDEO_ID"

# ─── 4. Poll until done, download ───────────────────────────────────────────
echo "→ [4/4] Жду завершения рендера..."
for i in $(seq 1 60); do
  sleep 5
  STATUS_RESP=$(curl -s "https://api.heygen.com/v1/video_status.get?video_id=$VIDEO_ID" \
    -H "X-Api-Key: $HEYGEN_API_TOKEN")
  STATUS=$(echo "$STATUS_RESP" | jq -r '.data.status // "unknown"')

  case "$STATUS" in
    completed)
      VIDEO_URL=$(echo "$STATUS_RESP" | jq -r '.data.video_url')
      echo "  ✓ Рендер завершён!"
      echo "→ Скачиваю..."
      curl -s -L -o "$OUTPUT/heygen_test_avatar.mp4" "$VIDEO_URL"
      echo ""
      echo "✓ Готово: $OUTPUT/heygen_test_avatar.mp4"
      echo "  Открой: open \"$OUTPUT/heygen_test_avatar.mp4\""
      exit 0
      ;;
    failed)
      echo "  ✗ Рендер провалился:"
      echo "$STATUS_RESP" | jq .
      exit 1
      ;;
    *)
      printf "  ... %s (%d/60)\r" "$STATUS" "$i"
      ;;
  esac
done

echo "  ⚠ Timeout (5 мин). Проверь вручную: video_id=$VIDEO_ID"
