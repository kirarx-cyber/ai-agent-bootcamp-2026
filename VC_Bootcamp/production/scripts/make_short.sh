#!/bin/bash
# make_short.sh — Pilot 1 · Type A · 60-сек вертикальный шорт
#
# Pipeline:
#   1. Скачать исходное YouTube видео (yt-dlp), если ещё нет
#   2. Вырезать клип по таймкоду (ffmpeg, без перекодирования)
#   3. Crop в 9:16 vertical (центральный кроп)
#   4. Mute оригинальное аудио
#   5. Сгенерировать voice-over через ElevenLabs API из текста
#   6. Свести: video (no audio) + voice (mp3) + intro/outro как text overlay
#   7. Burn-in subtitles через ffmpeg drawtext
#
# Зависимости: ffmpeg, yt-dlp, jq, curl
# ENV: ELEVENLABS_API_KEY (для шага 5; если не задана — пропускается, шаг 6 даёт silent video)
# Опционально: ELEVENLABS_VOICE_ID (по умолчанию — клонированный голос пользователя)

set -e

# ─── Auto-load .env.local если есть ──────────────────────────────────────────
ENV_FILE="$(cd "$(dirname "$0")/../.." && pwd)/.env.local"
if [ -f "$ENV_FILE" ]; then
  set -a
  source "$ENV_FILE"
  set +a
fi
# Поддержка обоих имён: ELEVENLABS_API_KEY (стандартное) или ELEVENLABS_API
: "${ELEVENLABS_API_KEY:=$ELEVENLABS_API}"

# ─── Параметры ───────────────────────────────────────────────────────────────
VIDEO_ID="0vZ_UVLhSQQ"                                    # Anthropic Claude.ai
CLIP_START="00:01:10"                                     # начало нужного фрагмента
CLIP_END="00:01:55"                                       # конец
ROOT="$(cd "$(dirname "$0")/.." && pwd)"                  # production/
SOURCE_DIR="$ROOT/sources"                                # кэш скачанных видео
OUTPUT_DIR="$ROOT/output"
SCRIPTS_DIR="$ROOT/voiceover_scripts"
SHORT_NAME="short_01_stage_task_rules"
VOICEOVER_TEXT="$SCRIPTS_DIR/${SHORT_NAME}.txt"
TTS_PROVIDER="${TTS_PROVIDER:-auto}"   # auto | yandex | elevenlabs | none
ELEVEN_VOICE_ID="${ELEVENLABS_VOICE_ID:-21m00Tcm4TlvDq8ikWAM}"
ELEVEN_MODEL="${ELEVENLABS_MODEL:-eleven_multilingual_v2}"
YANDEX_VOICE="${YANDEX_VOICE:-alena}"
YANDEX_LANG="${YANDEX_LANG:-ru-RU}"

# auto-detect provider если не задан
if [ "$TTS_PROVIDER" = "auto" ]; then
  if [ -n "$YANDEX_API_KEY" ] && [ -n "$YANDEX_FOLDER_ID" ]; then
    TTS_PROVIDER="yandex"
  elif [ -n "$ELEVENLABS_API_KEY" ]; then
    TTS_PROVIDER="elevenlabs"
  else
    TTS_PROVIDER="none"
  fi
fi

mkdir -p "$SOURCE_DIR" "$OUTPUT_DIR"

# ─── 1. Скачать исходник, если ещё нет ───────────────────────────────────────
SOURCE_FILE="$SOURCE_DIR/${VIDEO_ID}.mp4"
if [ ! -f "$SOURCE_FILE" ]; then
  echo "→ [1/7] Качаю исходник $VIDEO_ID через yt-dlp..."
  yt-dlp --no-playlist \
         -f 'bestvideo[ext=mp4][height<=1080]+bestaudio[ext=m4a]/best[ext=mp4]' \
         --merge-output-format mp4 \
         -o "$SOURCE_FILE" \
         "https://www.youtube.com/watch?v=$VIDEO_ID"
else
  echo "→ [1/7] Исходник уже скачан: $SOURCE_FILE"
fi

# ─── 2. Вырезать клип ────────────────────────────────────────────────────────
CLIP="$OUTPUT_DIR/${SHORT_NAME}_clip.mp4"
echo "→ [2/7] Вырезаю клип $CLIP_START → $CLIP_END..."
ffmpeg -y -i "$SOURCE_FILE" -ss "$CLIP_START" -to "$CLIP_END" \
       -c:v libx264 -c:a aac -preset fast -loglevel warning "$CLIP"

# ─── 3. Crop в 9:16 vertical ─────────────────────────────────────────────────
VERTICAL="$OUTPUT_DIR/${SHORT_NAME}_vertical.mp4"
echo "→ [3/7] Crop в 9:16 (1080×1920)..."
ffmpeg -y -i "$CLIP" \
       -vf "crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,setsar=1" \
       -c:v libx264 -preset fast -crf 18 -c:a copy -loglevel warning "$VERTICAL"

# ─── 4. Mute оригинал (мы накладываем русский voice-over) ────────────────────
MUTED="$OUTPUT_DIR/${SHORT_NAME}_muted.mp4"
echo "→ [4/7] Mute оригинала..."
ffmpeg -y -i "$VERTICAL" -c:v copy -an -loglevel warning "$MUTED"

# ─── 5. Voice-over через выбранный TTS-провайдер ─────────────────────────────
VOICE_MP3="$OUTPUT_DIR/${SHORT_NAME}_voice.mp3"
PURE_TEXT=""
if [ -f "$VOICEOVER_TEXT" ]; then
  PURE_TEXT=$(grep -v '^\[' "$VOICEOVER_TEXT" | grep -v '^$' | tr '\n' ' ')
fi

case "$TTS_PROVIDER" in
  yandex)
    echo "→ [5/7] Генерирую voice-over через Yandex SpeechKit (голос: $YANDEX_VOICE)..."
    HTTP_CODE=$(curl -s -o "$VOICE_MP3" -w "%{http_code}" -X POST \
      -H "Authorization: Api-Key ${YANDEX_API_KEY}" \
      --data-urlencode "text=${PURE_TEXT}" \
      --data-urlencode "voice=${YANDEX_VOICE}" \
      --data-urlencode "lang=${YANDEX_LANG}" \
      --data-urlencode "format=mp3" \
      --data-urlencode "folderId=${YANDEX_FOLDER_ID}" \
      "https://tts.api.cloud.yandex.net/speech/v1/tts:synthesize")
    if [ "$HTTP_CODE" != "200" ]; then
      echo "  ⚠ Yandex API вернул HTTP $HTTP_CODE:"
      cat "$VOICE_MP3"; echo
      VOICE_MP3=""
    elif [ ! -s "$VOICE_MP3" ]; then
      echo "  ⚠ Пустой ответ от Yandex."; VOICE_MP3=""
    fi
    ;;
  elevenlabs)
    echo "→ [5/7] Генерирую voice-over через ElevenLabs..."
    curl -s -X POST "https://api.elevenlabs.io/v1/text-to-speech/${ELEVEN_VOICE_ID}" \
         -H "xi-api-key: ${ELEVENLABS_API_KEY}" \
         -H "Content-Type: application/json" \
         -d "$(jq -n --arg t "$PURE_TEXT" --arg m "$ELEVEN_MODEL" \
               '{text:$t, model_id:$m, voice_settings:{stability:0.5, similarity_boost:0.75}}')" \
         --output "$VOICE_MP3"
    if [ ! -s "$VOICE_MP3" ] || ! file "$VOICE_MP3" | grep -qi audio; then
      echo "  ⚠ ElevenLabs вернул не-audio (вероятно гео-блок). Проверь ответ:"
      head -c 200 "$VOICE_MP3"; echo
      VOICE_MP3=""
    fi
    ;;
  none|*)
    echo "→ [5/7] Skip TTS (нет ключей ни для одного провайдера). Silent video."
    VOICE_MP3=""
    ;;
esac

# ─── 6. Сводим video + voice ─────────────────────────────────────────────────
WITH_VOICE="$OUTPUT_DIR/${SHORT_NAME}_with_voice.mp4"
if [ -n "$VOICE_MP3" ] && [ -f "$VOICE_MP3" ]; then
  echo "→ [6/7] Свожу видео и voice-over..."
  ffmpeg -y -i "$MUTED" -i "$VOICE_MP3" \
         -c:v copy -c:a aac -shortest -loglevel warning "$WITH_VOICE"
else
  cp "$MUTED" "$WITH_VOICE"
fi

# ─── 7. Финал: copy в production-папку с meaningful именем ───────────────────
FINAL="$OUTPUT_DIR/${SHORT_NAME}_FINAL.mp4"
mv "$WITH_VOICE" "$FINAL"

# Удаляем промежуточные файлы (clip, vertical, muted)
rm -f "$CLIP" "$VERTICAL" "$MUTED"

echo ""
echo "✓ Готово: $FINAL"
echo ""
echo "Следующие шаги (вручную):"
echo "  1. Открыть в CapCut / Submagic для добавления subtitles + intro/outro overlay"
echo "  2. Воспроизвести и проверить тайминг voice ↔ кадра"
echo "  3. Если voice не сел — отредактировать $VOICEOVER_TEXT и перезапустить"
