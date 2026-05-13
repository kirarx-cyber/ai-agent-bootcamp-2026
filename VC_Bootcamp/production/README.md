# Production Pipeline · Видео-контент буткемпа

> Три типа видео. Для каждого — свой pipeline. Тип 1 (avatar talking head) полностью автоматизирован. Типы 2 и 3 в процессе настройки.

## Структура

```
production/
├── README.md                          ← этот файл
├── VIDEO_TYPES.md                     ← 3 типа видео, pipeline-параметры, стратегия
├── SHORTS_TIPS.md                     ← 15 tips & tricks для шортсов (Тип 1)
├── scripts/
│   ├── generate_heygen.sh             ← ✅ Тип 1 · HeyGen avatar + voice → mp4
│   ├── make_short.sh                  ← Тип 2a · нарезка (yt-dlp → ffmpeg → ElevenLabs)
│   ├── make_short_v2.sh               ← Тип 2a · мульти-клип версия
│   ├── auth_setup.js                  ← разовая аутентификация в Claude.ai
│   ├── make_tutorial.js               ← Тип 2b · Playwright screencast
│   ├── compose_tutorial.sh            ← свести screencast + voice → mp4
│   ├── make_overlay.py                ← PIL intro/outro overlays
│   ├── test_heygen.sh                 ← тестовый скрипт HeyGen API
│   └── package.json                   ← Playwright deps
├── voiceover_scripts/                 ← тексты для озвучки
├── shorts_examples/                   ← reference-видео и фреймы
│   └── frames/                        ← heygen_01-05.jpg, live_01-05.jpg
├── auth/                              ← создаётся auth_setup.js (gitignore)
├── sources/                           ← кэш скачанных YouTube-исходников
└── output/                            ← финальные mp4 + промежуточные файлы
```

## Установка (один раз)

```bash
cd VC_Bootcamp/production/scripts
npm install                             # ставит playwright (~250 MB)
npx playwright install chromium         # ставит браузер (~200 MB)

# Опционально — для voice-over:
export ELEVENLABS_API_KEY=sk_...
export ELEVENLABS_VOICE_ID=<твой клон или Rachel дефолт>
```

ElevenLabs setup:
1. [elevenlabs.io](https://elevenlabs.io) → создать аккаунт (Free $0 — 10k символов/мес, Starter $5 — 30k)
2. Voice clone из 1–3 минут аудио (твой голос) → Settings → Voice ID → копировать
3. API key → Profile → API key → копировать

---

## Pilot 1 · Type A · 60-сек вертикальный шорт

**Тема:** «Stage + Task + Rules за 60 секунд» — anchor для маркетинга W1.
**Источник:** Anthropic Claude.ai (`0vZ_UVLhSQQ`), фрагмент 01:10–01:55, где они сами озвучивают концепт Stage/Task/Rules с примером (питч для streaming-app).

### Запуск

```bash
cd VC_Bootcamp/production
./scripts/make_short.sh
```

### Что делает

1. **yt-dlp** скачивает Anthropic-видео в `sources/0vZ_UVLhSQQ.mp4` (если ещё нет)
2. **ffmpeg** вырезает фрагмент 01:10–01:55
3. **ffmpeg** crop в 9:16 (1080×1920 vertical)
4. **ffmpeg** mute оригинального аудио (англ голос Anthropic убирается)
5. **ElevenLabs API** генерирует voice-over из `voiceover_scripts/short_01_stage_task_rules.txt`
6. **ffmpeg** сводит видео + русский voice в финальный mp4
7. **Output:** `output/short_01_stage_task_rules_FINAL.mp4`

### Что нужно вручную после автоматики

- Открыть в **CapCut** или **Submagic** — добавить:
  - Burned subtitles (русские по timeline)
  - Intro frame с текстом «Stage + Task + Rules за 60 секунд» (брендовая плашка)
  - Outro frame с CTA «12 мая · старт когорты»
  - Background music если нужен
- Опубликовать в Telegram-канале когорты + Reels/Shorts

**Время production**: 5 мин на запуск автоматики + 15–30 мин на ручную полировку.

---

## Pilot 2 · Type B · 3-мин screencast tutorial (без user)

**Тема:** «Memory в Claude.ai» — универсальный лайфхак для маркетинга и pre-watch.

### Запуск (первый раз)

```bash
cd VC_Bootcamp/production/scripts

# Шаг 1: разово залогиниться в Claude.ai (открывается окно браузера)
node auth_setup.js
# → войти в Claude.ai вручную → нажать Enter в терминале → state сохранён

# Шаг 2: записать screencast (Playwright прогоняет workflow автономно)
node make_tutorial.js
# → ~3 мин · окно открывается, кликает само, закрывается → output/tutorial_01_memory_screencast.webm

# Шаг 3: свести с voice-over в mp4
./compose_tutorial.sh
# → output/tutorial_01_memory_FINAL.mp4
```

### Запуск (последующие)

```bash
node make_tutorial.js && ./compose_tutorial.sh
```

### Что делает make_tutorial.js

1. Открывает Chromium с saved auth state → Claude.ai
2. Прогоняет 8 сцен по таймингам (см. комментарии в `make_tutorial.js`):
   - 0:00 — главная (intro)
   - 0:15 — открыть новый чат (показать «обычный flow без Memory»)
   - 0:35 — Settings → Memory
   - 1:00 — добавить факт
   - 1:30 — открыть новый чат, ввести промпт
   - 2:00 — пауза (voice объясняет лайфхак)
   - 2:30 — обратно в Memory
   - 2:50 — outro
3. Закрывает браузер → Playwright сохраняет .webm

### Что нужно вручную после автоматики

- Просмотреть финальный mp4 — проверить что **тайминг voice ↔ кадр совпадает**
- Если разъехалось — отредактировать `voiceover_scripts/tutorial_01_memory.txt` или таймауты `await wait()` в `make_tutorial.js`, перезапустить
- Burned subs (опционально) через Submagic / Captions

**Время production**: 5 мин setup + 3 мин screencast + 30 сек voice + 15 мин на проверку и подгонку timing.

### Известные риски Pilot 2

- **Селекторы Claude.ai** меняются. Если Anthropic обновляет UI, скрипт может промахнуться. Требует обновления `getByRole('link', { name: /memory/i })` под актуальный интерфейс.
- **Auth expires** через несколько недель → перезапустить `auth_setup.js`.
- **Нестабильность сети** → если страница не загрузилась, сцена покажет blank. Решение: увеличить timeout-ы.

---

## Карта W1 контента: руками vs автомат vs гибрид

| Артефакт | Тип | Как делается | Pилот? |
|---|---|---|---|
| **Short — Stage+Task+Rules** | A · 60 сек | 🤖 **make_short.sh** | ✅ ПИЛОТ 1 |
| **Tutorial — Memory в Claude.ai** | B · 3 мин | 🤖 **make_tutorial.js** + compose | ✅ ПИЛОТ 2 |
| Short — Один промпт, три поведения (тизер W1) | A · 60 сек | 🤖 нарезка из Riley Brown `_5xDx_lL9fQ` 0:00–7:00 | автомат, после пилотов |
| Short — Лайфхак про Memory | A · 60 сек | 🤖 нарезка из Riley Brown про Memory | автомат |
| Short — Лайфхак про Projects | A · 60 сек | 🤖 нарезка из Riley Brown | автомат |
| Short — Лайфхак про auto-accept в CC | A · 60 сек | 🤖 нарезка из IndyDevDan `Kf5-HWJPTIE` или `kFpLzCVLA20` | автомат · после W1 (для W2) |
| Short — Hooks в CC (5 типов) | A · 60 сек | 🤖 нарезка из IndyDevDan `J5B9UGTuNoM` | автомат · W6 |
| **R1.1** Формула промпта (полный 3-4 мин) | B · 3-4 мин | ✋ **руками** — простой workflow на Claude.ai | руками |
| **R1.2** Какую модель выбрать | B · 4 мин | ✋ **руками** — selector моделей в Claude.ai | руками |
| **R1.3** Три уровня Claude (5 мин tutorial) | B · 5 мин | 🔀 **гибрид**: Claude.ai-блок · Cowork-блок · Claude Code-блок | гибрид |
| **R1.4** Что я могу делегировать сегодня | B · 3 мин | 🎬 **animated slides** (Keynote / Canva) — нет интерфейса | руками |
| Demo-расшифровки (3 шт) для блока 45-60 | text | ✅ Готово · `teaching_kits/W1/demo_transcripts.md` | сделано |

### Легенда

- 🤖 **Автомат** — `make_short.sh` или `make_tutorial.js` делают всё, ты валидируешь результат
- ✋ **Руками** — ты записываешь screencast/voice сам в OBS / Loom / Screen Studio
- 🔀 **Гибрид** — комбинация (Playwright + ручной terminal-блок + Cowork сам себя ведёт)
- 🎬 **Animated slides** — без screen-record, через Keynote / After Effects / AI tools

### Стратегия запуска W1

1. **До старта (4 дня)**:
   - ✅ Pilot 1 + Pilot 2 проверить → если работают, сделать **R1.3 как гибрид** (3 видео-куска + один сценарий)
   - **R1.1, R1.2** — попросить тренера записать в Loom за 1 час суммарно (это handouts, не блокеры)
   - **R1.4** — animated slides отложить на после запуска
2. **Первая неделя когорты**:
   - Опубликовать Pilot 1 в Telegram (анонс/тизер W1)
   - Pilot 2 положить в LMS как pre-watch handout
3. **После запуска (W2 неделя)**:
   - На основе наработанного pipeline сгенерировать 5 коротких лайфхак-роллов из библиотеки (по одному в день)
   - R1.4 animated slides
4. **После W1 ретроспективы**:
   - Решить, нужен ли Computer Use API для будущих недель (W4 MCP, W5 кейсы)

---

## Что НЕ автоматизируется в обозримом будущем

- **R1.4 «Делегирование сегодня»** — концептуальный ролик с упражнением. Нет интерфейса, нет нарезки. Оптимально — animated slides + voice. (Возможно через Tome / Pictory если попробовать.)
- **R1.1, R1.2** — workflow на Claude.ai простой, его можно автоматизировать через Playwright, но **руками быстрее** для 30-секундных взаимодействий. Не стоит autoматизация.
- **R1.3 Claude Code-блок** — тебе всё равно нужен терминал на твоей машине. Computer Use Docker даст Linux desktop, но визуально это чужой Mac. Лучше руками.

---

## API стоимость (актуально на 2026-05)

| Сервис | План | Лимит | Достаточно для W1? |
|---|---|---|---|
| **ElevenLabs** Free | $0/мес | 10k символов/мес | На 6 коротких роликов хватит впритык |
| **ElevenLabs** Starter | $5/мес | 30k символов/мес | На 15+ роликов W1 + W2, рекомендую |
| **ElevenLabs** Creator | $22/мес | 100k символов + Voice Cloning | Когда нужен клон твоего голоса (после пилотов) |
| **Submagic** Pro | $20/мес | unlimited | Только если хочешь массово делать subs |
| **Anthropic API** | по токенам | — | Не нужно для пилотов (только для Computer Use Docker) |

**Рекомендация:** **ElevenLabs Starter $5/мес** для пилотов. Voice Cloning ($22/мес) только если первые ролики хорошо зайдут аудитории и захотим сразу много генерить.
