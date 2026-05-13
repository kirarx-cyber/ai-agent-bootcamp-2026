#!/bin/bash
# compose_tutorial.sh — Свести screencast (.webm) + voice-over (mp3 от ElevenLabs) → финальный mp4
#
# Запускается ПОСЛЕ make_tutorial.js
#
# ENV:  ELEVENLABS_API_KEY (если задана — генерим voice; иначе берём silent screencast)
#       ELEVENLABS_VOICE_ID (опц.)

set -e

# ─── Auto-load .env.local ────────────────────────────────────────────────────
ENV_FILE="$(cd "$(dirname "$0")/../.." && pwd)/.env.local"
if [ -f "$ENV_FILE" ]; then
  set -a
  source "$ENV_FILE"
  set +a
fi
: "${ELEVENLABS_API_KEY:=$ELEVENLABS_API}"

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUTPUT_DIR="$ROOT/output"
SCRIPTS_DIR="$ROOT/voiceover_scripts"

NAME="tutorial_01_memory"
SCREENCAST="$OUTPUT_DIR/${NAME}_screencast.webm"
VOICEOVER_TEXT="$SCRIPTS_DIR/${NAME}.txt"
VOICE_MP3="$OUTPUT_DIR/${NAME}_voice.mp3"
FINAL="$OUTPUT_DIR/${NAME}_FINAL.mp4"

TTS_PROVIDER="${TTS_PROVIDER:-auto}"
ELEVEN_VOICE_ID="${ELEVENLABS_VOICE_ID:-21m00Tcm4TlvDq8ikWAM}"
ELEVEN_MODEL="${ELEVENLABS_MODEL:-eleven_multilingual_v2}"
YANDEX_VOICE="${YANDEX_VOICE:-alena}"
YANDEX_LANG="${YANDEX_LANG:-ru-RU}"

if [ "$TTS_PROVIDER" = "auto" ]; then
  if [ -n "$YANDEX_API_KEY" ] && [ -n "$YANDEX_FOLDER_ID" ]; then
    TTS_PROVIDER="yandex"
  elif [ -n "$ELEVENLABS_API_KEY" ]; then
    TTS_PROVIDER="elevenlabs"
  else
    TTS_PROVIDER="none"
  fi
fi

if [ ! -f "$SCREENCAST" ]; then
  echo "✗ Нет screencast: $SCREENCAST"
  echo "  Сначала запусти: node scripts/make_tutorial.js"
  exit 1
fi

# ─── 1. Voice-over через выбранный TTS-провайдер ─────────────────────────────
PURE_TEXT=""
if [ -f "$VOICEOVER_TEXT" ]; then
  PURE_TEXT=$(grep -v '^\[' "$VOICEOVER_TEXT" | grep -v '^$' | tr '\n' ' ')
fi

case "$TTS_PROVIDER" in
  yandex)
    echo "→ Генерирую voice-over через Yandex SpeechKit (голос: $YANDEX_VOICE)..."
    HTTP_CODE=$(curl -s -o "$VOICE_MP3" -w "%{http_code}" -X POST \
      -H "Authorization: Api-Key ${YANDEX_API_KEY}" \
      --data-urlencode "text=${PURE_TEXT}" \
      --data-urlencode "voice=${YANDEX_VOICE}" \
      --data-urlencode "lang=${YANDEX_LANG}" \
      --data-urlencode "format=mp3" \
      --data-urlencode "folderId=${YANDEX_FOLDER_ID}" \
      "https://tts.api.cloud.yandex.net/speech/v1/tts:synthesize")
    if [ "$HTTP_CODE" != "200" ]; then
      echo "  ⚠ Yandex API вернул HTTP $HTTP_CODE:"; cat "$VOICE_MP3"; echo; VOICE_MP3=""
    fi
    ;;
  elevenlabs)
    echo "→ Генерирую voice-over через ElevenLabs..."
    curl -s -X POST "https://api.elevenlabs.io/v1/text-to-speech/${ELEVEN_VOICE_ID}" \
         -H "xi-api-key: ${ELEVENLABS_API_KEY}" \
         -H "Content-Type: application/json" \
         -d "$(jq -n --arg t "$PURE_TEXT" --arg m "$ELEVEN_MODEL" \
               '{text:$t, model_id:$m, voice_settings:{stability:0.5, similarity_boost:0.75}}')" \
         --output "$VOICE_MP3"
    if ! file "$VOICE_MP3" | grep -qi audio; then VOICE_MP3=""; fi
    ;;
  *)
    echo "→ Skip TTS. Silent screencast."; VOICE_MP3=""
    ;;
esac

# ─── 2. Сводим в mp4 ─────────────────────────────────────────────────────────
if [ -n "$VOICE_MP3" ] && [ -s "$VOICE_MP3" ]; then
  echo "→ Свожу screencast + voice → mp4..."
  ffmpeg -y -i "$SCREENCAST" -i "$VOICE_MP3" \
         -c:v libx264 -preset fast -crf 22 -c:a aac \
         -map 0:v -map 1:a -shortest -loglevel warning "$FINAL"
else
  echo "→ Конвертирую silent screencast в mp4..."
  ffmpeg -y -i "$SCREENCAST" -c:v libx264 -preset fast -crf 22 -an \
         -loglevel warning "$FINAL"
fi

echo ""
echo "✓ Готово: $FINAL"
