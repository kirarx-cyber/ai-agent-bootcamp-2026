#!/bin/bash
# make_short_v2.sh — Pilot 1 v2 · Type A · 60-сек вертикальный шорт
# Multi-clip композиция: intro overlay → 2-3 коротких интерфейсных клипа из блогера → outro overlay
# Voice-over твой голос поверх (ElevenLabs voice clone), оригинал muted.
#
# Управление через CONFIG ниже — меняешь ID/таймкоды/тексты, перезапускаешь.
#
# Зависимости: ffmpeg, yt-dlp, jq, curl

set -e

# ─── Auto-load .env.local ────────────────────────────────────────────────────
ENV_FILE="$(cd "$(dirname "$0")/../.." && pwd)/.env.local"
if [ -f "$ENV_FILE" ]; then set -a; source "$ENV_FILE"; set +a; fi
: "${ELEVENLABS_API_KEY:=$ELEVENLABS_API}"

# ─── CONFIG · Auto Memory из Riley Brown ─────────────────────────────────────
SHORT_NAME="short_02_auto_memory"
SOURCE_VIDEO_ID="_5xDx_lL9fQ"      # Riley Brown
SOURCE_URL="https://www.youtube.com/watch?v=${SOURCE_VIDEO_ID}"

# Мульти-клипы: [start_sec, duration_sec] относительно ИСХОДНИКА
# Сумма durations + intro + outro ≈ 60 сек целевая длина
CLIP_1_START="00:33:05"; CLIP_1_DUR="13"
CLIP_2_START="00:33:18"; CLIP_2_DUR="17"
CLIP_3_START="00:33:35"; CLIP_3_DUR="20"

# Intro/outro как сплошной чёрный фон с текстом, длительность задаётся
INTRO_TEXT="Auto Memory"
INTRO_SUB="Фича Claude, про которую ты не знал"
INTRO_DUR="5"

OUTRO_TEXT="Включи Memory"
OUTRO_SUB="Settings → Memory · 30 секунд"
OUTRO_DUR="5"

# Voice
TTS_PROVIDER="${TTS_PROVIDER:-elevenlabs}"
ELEVEN_VOICE_ID="${ELEVENLABS_VOICE_ID:-21m00Tcm4TlvDq8ikWAM}"
ELEVEN_MODEL="${ELEVENLABS_MODEL:-eleven_multilingual_v2}"
YANDEX_VOICE="${YANDEX_VOICE:-filipp}"
YANDEX_LANG="${YANDEX_LANG:-ru-RU}"

# ─── Paths ───────────────────────────────────────────────────────────────────
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SOURCE_DIR="$ROOT/sources"; OUTPUT_DIR="$ROOT/output"; SCRIPTS_DIR="$ROOT/voiceover_scripts"
mkdir -p "$SOURCE_DIR" "$OUTPUT_DIR"
SOURCE_FILE="$SOURCE_DIR/${SOURCE_VIDEO_ID}.mp4"
TMP="$OUTPUT_DIR/_tmp_${SHORT_NAME}"
mkdir -p "$TMP"
VOICEOVER_TEXT="$SCRIPTS_DIR/${SHORT_NAME}.txt"

# ─── 1. Download source if missing ───────────────────────────────────────────
if [ ! -f "$SOURCE_FILE" ]; then
  echo "→ [1/8] yt-dlp скачивает $SOURCE_VIDEO_ID..."
  yt-dlp --no-playlist -f 'bestvideo[ext=mp4][height<=1080]+bestaudio[ext=m4a]/best[ext=mp4]' \
         --merge-output-format mp4 -o "$SOURCE_FILE" "$SOURCE_URL"
else
  echo "→ [1/8] Исходник: $SOURCE_FILE"
fi

# ─── 2. Cut 3 clips (без аудио — оригинал нам не нужен, голос свой) ──────────
echo "→ [2/8] Вырезаю 3 клипа..."
for i in 1 2 3; do
  START_VAR="CLIP_${i}_START"; DUR_VAR="CLIP_${i}_DUR"
  ffmpeg -y -ss "${!START_VAR}" -i "$SOURCE_FILE" -t "${!DUR_VAR}" \
         -c:v libx264 -preset fast -crf 22 -an -loglevel warning \
         "$TMP/clip_${i}.mp4"
done

# ─── 3. Crop clips to 9:16 (1080×1920) ───────────────────────────────────────
echo "→ [3/8] Crop клипов в 9:16..."
for i in 1 2 3; do
  ffmpeg -y -i "$TMP/clip_${i}.mp4" \
         -vf "crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,setsar=1" \
         -c:v libx264 -preset fast -crf 18 -an -loglevel warning \
         "$TMP/v_${i}.mp4"
done

# ─── 4. Build intro & outro (PNG via PIL → loop в video) ─────────────────────
echo "→ [4/8] Делаю intro/outro overlays через PIL..."
python3 "$(dirname "$0")/make_overlay.py" "$TMP/intro.png" "0f172a" "ffffff" "$INTRO_TEXT" "$INTRO_SUB"
python3 "$(dirname "$0")/make_overlay.py" "$TMP/outro.png" "4f46e5" "ffffff" "$OUTRO_TEXT" "$OUTRO_SUB"

ffmpeg -y -loop 1 -framerate 30 -i "$TMP/intro.png" -t "$INTRO_DUR" \
  -c:v libx264 -pix_fmt yuv420p -preset fast -crf 18 -an -loglevel warning \
  "$TMP/intro.mp4"
ffmpeg -y -loop 1 -framerate 30 -i "$TMP/outro.png" -t "$OUTRO_DUR" \
  -c:v libx264 -pix_fmt yuv420p -preset fast -crf 18 -an -loglevel warning \
  "$TMP/outro.mp4"

# ─── 5. Concat all parts via concat demuxer ──────────────────────────────────
echo "→ [5/8] Склеиваю intro + clips + outro..."
cat > "$TMP/concat_list.txt" << EOF
file 'intro.mp4'
file 'v_1.mp4'
file 'v_2.mp4'
file 'v_3.mp4'
file 'outro.mp4'
EOF

ffmpeg -y -f concat -safe 0 -i "$TMP/concat_list.txt" \
       -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -an \
       -loglevel warning "$TMP/concat.mp4"

# ─── 6. TTS voice-over ───────────────────────────────────────────────────────
VOICE_MP3="$TMP/voice.mp3"
PURE_TEXT=""
if [ -f "$VOICEOVER_TEXT" ]; then
  PURE_TEXT=$(grep -v '^\[' "$VOICEOVER_TEXT" | grep -v '^"' | grep -v '^$' | tr '\n' ' ')
fi

case "$TTS_PROVIDER" in
  elevenlabs)
    echo "→ [6/8] ElevenLabs voice (ID ${ELEVEN_VOICE_ID})..."
    curl -s -X POST "https://api.elevenlabs.io/v1/text-to-speech/${ELEVEN_VOICE_ID}" \
         -H "xi-api-key: ${ELEVENLABS_API_KEY}" -H "Content-Type: application/json" \
         -d "$(jq -n --arg t "$PURE_TEXT" --arg m "$ELEVEN_MODEL" \
               '{text:$t, model_id:$m, voice_settings:{stability:0.5, similarity_boost:0.75}}')" \
         --output "$VOICE_MP3"
    if ! file "$VOICE_MP3" | grep -qi audio; then
      echo "  ⚠ ElevenLabs вернул не-audio, проверь VPN."; head -c 200 "$VOICE_MP3"; echo
      VOICE_MP3=""
    fi
    ;;
  yandex)
    echo "→ [6/8] Yandex SpeechKit voice ($YANDEX_VOICE)..."
    HTTP=$(curl -s -o "$VOICE_MP3" -w "%{http_code}" -X POST \
      -H "Authorization: Api-Key ${YANDEX_API_KEY}" \
      --data-urlencode "text=${PURE_TEXT}" \
      --data-urlencode "voice=${YANDEX_VOICE}" \
      --data-urlencode "lang=${YANDEX_LANG}" \
      --data-urlencode "format=mp3" \
      --data-urlencode "folderId=${YANDEX_FOLDER_ID}" \
      "https://tts.api.cloud.yandex.net/speech/v1/tts:synthesize")
    [ "$HTTP" != "200" ] && { echo "  ⚠ Yandex HTTP $HTTP"; cat "$VOICE_MP3"; VOICE_MP3=""; }
    ;;
  *)
    echo "→ [6/8] Skip TTS — silent video."; VOICE_MP3=""
    ;;
esac

# ─── 7. Mix voice with video ─────────────────────────────────────────────────
FINAL="$OUTPUT_DIR/${SHORT_NAME}_FINAL.mp4"
if [ -n "$VOICE_MP3" ] && [ -f "$VOICE_MP3" ]; then
  echo "→ [7/8] Свожу video + voice в финальный mp4..."
  # Видео может быть длиннее голоса или наоборот — обрезаем по shortest
  ffmpeg -y -i "$TMP/concat.mp4" -i "$VOICE_MP3" \
         -c:v copy -c:a aac -shortest -loglevel warning "$FINAL"
else
  cp "$TMP/concat.mp4" "$FINAL"
fi

# ─── 8. Cleanup ──────────────────────────────────────────────────────────────
rm -rf "$TMP"
echo ""
echo "✓ Готово: $FINAL"
echo ""
echo "Длительность ролика: $((INTRO_DUR + CLIP_1_DUR + CLIP_2_DUR + CLIP_3_DUR + OUTRO_DUR)) сек видео"
echo "Voice длительность зависит от TTS — проверь open и поправь $VOICEOVER_TEXT если рассинхрон."
