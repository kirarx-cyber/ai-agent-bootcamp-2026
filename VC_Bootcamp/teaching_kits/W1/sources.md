# W1 · Sources map

Карта: какие части локального корпуса (`active/content_research/`) использованы в `theory.md` и других артефактах W1.

Последнее обновление: 2026-05-10.

---

## Использовано из локального корпуса (GitHub repos + PDF)

| Секция theory.md | Файл / папка | Что оттуда взято |
|---|---|---|
| §1 AI Mindset · 4D | `courses/pdfs/anthropic_ai_fluency_cheat_sheet.pdf` | Определение AI Fluency, 4D (Delegation/Description/Discernment/Diligence), 3 mode (Automation/Augmentation/Agency) |
| §3 Stage+Task+Rules · якорь | `courses/pdfs/anthropic_ai_fluency_cheat_sheet.pdf` | Description-блок (Product / Process / Performance) — основа маппинга на Stage/Task/Rules |
| §3 Stage+Task+Rules · Golden Rule | `courses/repos/anthropics-prompt-eng-tutorial/Anthropic 1P/02_Being_Clear_and_Direct.ipynb` | Цитата «Claude has no context...», Golden Rule of Clear Prompting |
| §3 Stage+Task+Rules · шаблон | `courses/repos/anthropics-prompt-eng-tutorial/Anthropic 1P/09_Complex_Prompts_from_Scratch.ipynb` | Career Coach + Legal как референс структурного промпта |
| §5 Cowork · workflows vs agents язык | `courses/pdfs/anthropic_building_effective_agents_2024-12-19.html` | Только для подготовки спикера (термины workflow / agent / patterns) |

Все пути — относительно `active/content_research/`.

---

## Использовано из YouTube-корпуса (транскрипты)

| Секция / артефакт | Канал | Видео | ID | Транскрипт |
|---|---|---|---|---|
| §2 Три эры LLM · Software 1.0/2.0/3.0 | **Karpathy** | Software Is Changing (Again) | `LCEmiRjPEtQ` | `youtube/karpathy/transcripts/LCEmiRjPEtQ.txt` (8,253 слов) |
| §2 Три эры LLM · pre-watch | **Karpathy** | How I Use LLMs | `EWvNQjAaOHw` | `youtube/karpathy/transcripts/EWvNQjAaOHw.txt` (25,282 слов) |
| §2 Три эры LLM · тренд-рамка | **AI Jason** | This vibe coding trend will DOMINATE 2026 | `rlVUKdQZM6Y` | пока нет, в inventory |
| speaker_brief · pre-watch альтернатива | **No Code MBA** | FULL Claude Tutorial For Beginners (Full Course) | `Xg55nTrbYYY` | пока нет, в inventory |
| speaker_brief · pre-watch альтернатива | **No Code MBA** | FULL Claude Cowork Tutorial (Zero to PRO) | `JdQ_FHgP5ms` | пока нет, в inventory |

---

## Использовано из внешних источников (не локально)

| Секция | Источник | Зачем |
|---|---|---|
| §2 Три эры LLM | Riley Brown · «Claude is Taking Over», 0–7 мин (`_5xDx_lL9fQ`) | Frame трёх эр (Chat/Cowork/Code) — pre-watch для студентов |
| §2 Три эры LLM | Anthropic · Getting started with Claude.ai (5 мин) (`0vZ_UVLhSQQ`) | Pre-watch, дублирует R1.1/R1.2 |
| §3 формула в развёрнутом виде | Prompting 101 видео (Code w/ Claude 2025) — `youtube.com/watch?v=ysPbXH0LpIE` | 8-элементная развёртка Stage/Task/Rules (для спикера) |
| §1 AI Fluency полностью | `anthropic.skilljar.com/ai-fluency-framework-foundations` | Подготовка спикера. Не для студентов. |

---

## Что НЕ использовали (намеренно отложили на будущие недели)

| Источник | Причина | Где пригодится |
|---|---|---|
| Anthropic interactive tutorial · главы 6 (CoT), 7 (Few-shot), 8 (Hallucinations) | Слишком рано в W1 | W3 Context Engineering |
| Anthropic Effective Context Engineering статья | W3-якорь, не W1 | W3 |
| Building Effective Agents · 5 паттернов | Якорь W5 | W5 |
| Google Prompt Engineering whitepaper | Альтернативная школа | W3 (сравнение школ) |
| OpenAI Cookbook GPT-5 prompting guide | Альтернативная школа | W3 |
| Microsoft / HF / LangChain materials | Не покрывают W1-блоки | W4–W6 |
| **Cole Medin · Context Engineering is the New Vibe Coding** | W3-якорь | W3 |
| **Sam Witteveen · Claude Agent Skills Explained** (4 видео) | Skills — это W3 | W3 |
| **Cole Medin · ULTIMATE n8n RAG Template** | n8n — это W4 | W4 |
| **Corbin Brown · Thumio $1M + Google Funding** | Кейс для W6 | W5/W6 |

---

## Артефакты W1 (полный инвентарь)

| Файл | Тип | Создан | Описание |
|---|---|---|---|
| `theory.md` | теория | 2026-05-08, обновлён 2026-05-10 | Теоретическая база W1, 6 секций по блокам программы |
| `speaker_brief.md` | спикер | 2026-05-08, обновлён 2026-05-10 | Настольный план обоих лайвов (Вт + Чт) |
| `board_briefs.md` | команда | 2026-05-10 | Заметки по 6 доскам (W1-L1-1 … W1-L2-3) |
| `homework_brief.md` | студент + тренер | 2026-05-10 | HW1 с чек-листом и разблокировками |
| `r_rolls.md` | производство | 2026-05-10 | Сценарии R1.1–R1.4 (pre-watch + соцсети) |
| `demo_transcripts.md` | спикер | 2026-05-10 | 3 синтетические расшифровки для Лайв 1 демо |
| `sources.md` | мета | 2026-05-08, обновлён 2026-05-10 | Этот файл — карта источников |

### Доски (6 шт.)

| ID | Файл | Лайв · блок |
|---|---|---|
| W1-L1-1 | `boards/W1/W1-L1-1_three-tiers-claude` | Лайв 1 · 0–15 |
| W1-L1-2 | `boards/W1/W1-L1-2_three-eras-of-llm` | Лайв 1 · 15–30 |
| W1-L1-3 | `boards/W1/W1-L1-3_stage-task-rules` | Лайв 1 · 45–60 |
| W1-L2-1 | `boards/W1/W1-L2-1_cowork-in-action` | Лайв 2 · 15–30 |
| W1-L2-2 | `boards/W1/W1-L2-2_claude-features-catalog` | Лайв 2 · 30–45 |
| W1-L2-3 | `boards/W1/W1-L2-3_hw1-checklist` | Лайв 2 · 75–90 |

Кандидат для W2: `boards/parking/W2-candidate_ai-landscape`.

---

## Команды для обновления локальных источников

```bash
# обновить все GitHub-репо
cd active/content_research/courses/repos && for d in */; do (cd "$d" && git pull --depth=1 2>&1 | head -1); done

# перезакачать PDF/HTML
curl -sL -o active/content_research/courses/pdfs/anthropic_ai_fluency_cheat_sheet.pdf \
  https://www-cdn.anthropic.com/4396730ed190e691a3712cf2fd6bfe35509deca2.pdf
curl -sL -A "Mozilla/5.0" -o active/content_research/courses/pdfs/anthropic_building_effective_agents_2024-12-19.html \
  https://www.anthropic.com/research/building-effective-agents

# обновить YouTube-транскрипты (перезагрузить конкретное видео)
cd active/content_research/youtube/karpathy/transcripts && \
  yt-dlp --write-auto-sub --sub-lang en --skip-download -o "%(id)s" "https://www.youtube.com/watch?v=VIDEO_ID"
```
