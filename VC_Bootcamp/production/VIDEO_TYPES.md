# Типы видео · Production Map

> 3 типа видео в курсе. Для каждого — что автоматизируется, что руками. Цель: чётко понимать, что Claude Code pipeline делает за тебя, а где нужен человек.

---

## Тип 1 · Шорт-лайфхак (vertical 9:16, 30–60 сек)

**Цель:** один конкретный приём / фича / хак.
**Где живёт:** Telegram-канал когорты, Reels, Shorts, TikTok.
**Пример:** «Auto Memory в Claude.ai — включи за 30 секунд».

| Компонент | Автоматизируется? | Как |
|---|---|---|
| **Голос** | ✅ да | ElevenLabs voice clone (pipeline работает) |
| **Avatar (talking head)** | ✅ да | HeyGen API — генерация аватара из скрипта |
| **Скринкаст интерфейса** | 🔀 частично | Playwright для web-UI (Claude.ai, Cowork); руками для CLI/desktop |
| **Intro/outro overlay** | ✅ да | PIL + ffmpeg (pipeline работает) |
| **Субтитры** | ✅ да | CapCut / Submagic / Captions |
| **Финальная сборка** | ✅ да | ffmpeg concat (pipeline работает) |
| **Crop блогерского видео** | ❌ нет | Не работает: кроп horizontal→vertical режет UI. Отказались. |

**Визуал-стратегия (вместо кропа блогера):**
- **Вариант A · Нативный vertical скринкаст:** Playwright с viewport 1080×1920 делает скринкаст Claude.ai в вертикальном формате. Выглядит как «запись с телефона».
- **Вариант B · HeyGen avatar + горизонтальный скринкаст в фрейме:** HeyGen генерирует talking-head вверху (30%), скринкаст — внизу (70%). Как TikTok-формат «человек объясняет + экран».
- **Вариант C · Горизонтальный скринкаст + letterbox:** горизонтальный UI по центру, чёрные/брендовые полосы сверху/снизу с текстом-подсказкой.

**Что НЕЛЬЗЯ автоматизировать:**
- Скринкаст Claude Code CLI (terminal) — нужна реальная сессия CC на твоём компе. Записываешь OBS / Screen Studio.
- Скринкаст desktop-приложений (VS Code, Cursor) — то же самое.

---

## Тип 2 · Tutorial-screencast (horizontal 16:9, 3–10 мин)

**Цель:** пошаговое объяснение фичи / workflow. Студент смотрит и повторяет.
**Где живёт:** LMS (pre-watch), YouTube канал курса, email-sequence.
**Пример:** «Три уровня Claude: Chat / Cowork / Code» (R1.3).

| Компонент | Автоматизируется? | Как |
|---|---|---|
| **Голос** | ✅ да | ElevenLabs voice clone |
| **Скринкаст Claude.ai / Cowork (web)** | ✅ да | Playwright screencast (pipeline готов: `make_tutorial.js`) |
| **Скринкаст Claude Code CLI** | ✋ руками | Ты запускаешь Claude Code + Screen Studio / OBS |
| **Скринкаст IDE (VS Code, Cursor)** | ✋ руками | Ты записываешь + voice-over |
| **Avatar overlay** | ✅ да | HeyGen (если нужен talking-head в углу) |
| **Субтитры** | ✅ да | Descript / CapCut auto-subs |
| **Сборка** | ✅ да | `compose_tutorial.sh` |

**Визуал-стратегия:**
- Основа — **горизонтальный скринкаст** (1280×720 или 1920×1080).
- Голос отдельно (ElevenLabs из скрипта) → накладывается в Descript / CapCut.
- Если нужен avatar — HeyGen делает talking-head overlay (picture-in-picture в углу).

**Что НЕЛЬЗЯ автоматизировать:**
- Сценарии, требующие **Claude Code CLI** или **IDE** — ты записываешь руками. Голос можешь наложить после через pipeline.
- Сценарии с **real-time correction** (ошибка в эфире → исправление) — только live, не Playwright.

---

## Тип 3 · Concept-explainer (horizontal или vertical, 1–3 мин)

**Цель:** объяснить абстрактную концепцию (формула, mindset, framework). Без интерфейса.
**Где живёт:** pre-watch, Telegram, YouTube, маркетинг.
**Пример:** «Что я могу делегировать сегодня» (R1.4), «Stage + Task + Rules за 60 сек».

| Компонент | Автоматизируется? | Как |
|---|---|---|
| **Голос** | ✅ да | ElevenLabs voice clone |
| **Avatar (talking head)** | ✅ да | HeyGen — главный визуал для этого типа |
| **Слайды / графика** | 🔀 частично | PNG рендеры наших Excalidraw-досок; Canva / Keynote для animated slides |
| **Субтитры** | ✅ да | Auto-subs |
| **Сборка** | ✅ да | ffmpeg |

**Визуал-стратегия:**
- **HeyGen avatar** как «ведущий» — говорит в камеру, озвучивает концепт.
- **Слайды появляются рядом** (split-screen или full-screen между фразами).
- Слайды = PNG наших Excalidraw-досок (уже готовы!).
- Этот тип **максимально автоматизируем**: скрипт → HeyGen API → голос → сборка.

**Что НЕЛЬЗЯ автоматизировать:**
- Если нужен **реальный человек** (а не avatar) — записываешь руками.
- Если слайды анимированные (не статичные PNG) — делаешь в Keynote / After Effects.

---

## W1 видео-контент

### Tips & Tricks шортсы (Тип 1 · avatar talking head)

Полный список в `SHORTS_TIPS.md`. Pipeline: текст → `generate_heygen.sh` → готовый mp4.
Не дублируют Excalidraw-доски (те показываются вживую на лайвах).

### Скринкасты и tutorials (Тип 2 · screencast + voice)

| ID | Тема | Pipeline | Статус |
|---|---|---|---|
| SH-01 | Auto Memory в Claude.ai | Playwright vertical | pipeline не настроен |
| SH-02 | Projects в Claude.ai | Playwright vertical | pipeline не настроен |
| SH-03 | Scheduled tasks в Cowork | Playwright | pipeline не настроен |
| SH-05 | Auto-accept режим в CC | Ручная запись CLI | ✋ Дима |
| SH-06 | Slash commands в CC | Ручная запись CLI | ✋ Дима |

### Live + аватар-озвучка (Тип 3 · запись + overlay)

Пока нет материалов. Будет актуально после первых лайвов — запись экрана/демо + аватар поверх.

---

## Pipeline-компоненты

### Что работает ✅

| Компонент | Файл | Статус |
|---|---|---|
| **HeyGen avatar + voice (Avatar IV)** | `scripts/generate_heygen.sh` | ✅ **ГОТОВ** — полный pipeline: скрипт → API → poll → download |
| Voice clone (ElevenLabs → HeyGen) | Голос подключен в HeyGen | ✅ "Dima Voice" `045fe2235d524511af2795b7b35ad2d2` |
| Multi-clip compositor | `scripts/make_short_v2.sh` | ✅ работает (intro/outro + clips + voice) |
| Intro/outro overlays (PIL) | `scripts/make_overlay.py` | ✅ |
| Playwright screencast (web) | `scripts/make_tutorial.js` | ✅ ready (нужен `npm install` + auth) |
| Voice + video merge | `scripts/compose_tutorial.sh` | ✅ |
| Source video download | yt-dlp pipeline | ✅ |
| Image upload в HeyGen | curl → `upload.heygen.com/v1/asset` | ✅ для фонов и слайдов |

### HeyGen API · Валидированные параметры (2026-05-11)

```
Avatar Look ID: 5a075421b5c544f98cc3ffdbb487cff5
Voice ID:       045fe2235d524511af2795b7b35ad2d2  (Dima Voice)
Avatar IV:      use_avatar_iv_model: true          (жестикуляция руками)
Speed:          0.95

Вертикалка (9:16):  dimension 1080×1920, scale 2.5
Горизонталка (16:9): dimension 1920×1080, scale 1.0
```

Reference-ролик: HeyGen video ID `6839dc0da79046a9a6741715b1faedda` — эталон качества.

### Что нужно добавить

| Компонент | Для чего | Усилия |
|---|---|---|
| **Playwright vertical viewport** | Тип 2 вертикальные скринкасты | ~30 мин (изменить viewport в make_tutorial.js) |
| **CapCut / Submagic авто-субтитры** | Все типы (burned subs) | Ручной шаг или API ($20/мес) |
| **HeyGen multi-scene + screencast bg** | Тип 2 (аватар PiP + скринкаст фоном) | Не тестировали, API поддерживает |

---

## Примеры и reference

**Reference-ролик (эталон качества):**
- HeyGen video ID: `6839dc0da79046a9a6741715b1faedda`
- Формат: 720×1280 (вертикалка), 26 сек
- Look: `5a075421b5c544f98cc3ffdbb487cff5` (студия, микрофон, жестикуляция)
- Голос: Dima Voice (ElevenLabs clone через HeyGen)
- Фреймы сохранены в `shorts_examples/frames/`

**Тестовые ролики pipeline (в output/):**
- `T06_G_vertical_scaled.mp4` — вертикалка с Avatar IV, совпадает с reference
- `T06_E_preset_5a07.mp4` — горизонталка 1920×1080, тот же look
- `pipeline_test4_matting_centered.mp4` — тест matting (для PiP-overlay в будущем)

---

## Стратегия производства видео

### Тип 1 · Avatar talking head → ✅ PIPELINE ГОТОВ

**Что:** Аватар говорит в камеру, лайфхаки и кейсы. Без скринкастов, без досок.
**Pipeline:** текст → `generate_heygen.sh` → HeyGen API (Avatar IV) → mp4.
**Время:** ~2 мин на генерацию, ~1 мин на скачивание.
**Контент:** `SHORTS_TIPS.md` — 15 роликов (кейсы с цифрами, детали интерфейса, приёмы).

### Тип 2 · Tutorial-screencast → pipeline частично готов

**Что:** Скринкаст интерфейса + голос (+ опционально аватар PiP).
**Pipeline:** Playwright screencast → HeyGen голос → ffmpeg сборка.
**Блокер:** Playwright viewport для вертикалки не настроен. Для горизонтали — готов.

### Тип 3 · Live + аватар-озвучка → НЕ начинали

**Что:** Записанный скринкаст/демо + аватар накладывается поверх с озвучкой.
**Pipeline:** запись экрана → upload в HeyGen как video background → аватар PiP поверх.
**Статус:** API поддерживает (video background + avatar circle/matting), не тестировали.

### R-роллы W1 — НЕ дублируем доски

R1.1–R1.4 пересекаются с Excalidraw-досками, которые показываются вживую на лайвах. Отдельные видео по тем же темам не нужны. Вместо них — tips & tricks из `SHORTS_TIPS.md`.

### Приоритеты производства

1. ✅ **Avatar talking head** (Тип 1) — pipeline готов, генерируем из `SHORTS_TIPS.md`
2. **Tutorial-screencast** (Тип 2) — доделать Playwright vertical viewport
3. **Live + overlay** (Тип 3) — тестировать по мере появления записей лайвов
4. **Ручные записи** (CLI, IDE) — Дима записывает, pipeline только для voice/subs
