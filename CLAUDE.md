# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project nature

This repo is **not code** — it's a content/methodology project for a 6-week AI Agent Bootcamp (Claude Code). Work consists of editing HTML pages, Markdown docs, CSV tables, Excalidraw boards and assembling output packages.

**GitHub:** https://github.com/dkoraitest/ai-agent-bootcamp (private)
**Vercel:** https://bootcamp-v2.vercel.app

## Working language

- Documentation is written in **Russian**. Keep technical terms in English without translation (agent, workflow, RAG, prompt, eval).
- Tone: direct, concrete, action-oriented. No hedging ("возможно, было бы неплохо..."). See [.cursor/rules/01_writing_style.md](.cursor/rules/01_writing_style.md) for full rules.
- File naming: `snake_case.md`, `kebab-case.json`, folders `lowercase`/`snake_case`. IDs in tables are prefixed: `A001` (assets), `S01` (skills), `HW01` (assignments), `R001` (research).

## Single source of truth — critical rule

**Active workspace is `VC_Bootcamp/`** (v2, 6-week Claude Code program, deployed at https://bootcamp-v2.vercel.app). Это и есть live-источник истины.

1. **Edit in `VC_Bootcamp/`**, not in `archive/`. Never create new versions (`_v3`, `_new`, …) — edit existing files in place.
2. **Snapshots** старого процесса заморожены в `archive/docs/milestones/Mx_*_snapshot.md`. Они исторические, не редактировать.
3. `active/` — генерируемые рабочие файлы любой сессии. `cleanup-active` skill периодически чистит. Не складывать сюда load-bearing вещи.
4. `tmp/` — scratch-работа, регулярно подчищается.
5. `intake/` — raw research materials. `intake/yt/deep_analysis/` ещё активно используется для v2 контента (см. план каталога контекста); остальное — read-only.
6. `archive/` — застывший snapshot 8-недельной n8n-программы (`docs/`, `tables/`, `output/`, `notion/`). Сохраняем для истории и переиспользования материалов; **не строить новые артефакты на её базе**. Подробнее — [archive/README.md](archive/README.md).

## CSV conventions (v2)

Активные таблицы v2 живут в `VC_Bootcamp/*.csv` с суффиксом `_v2`:
- `assignments_v2.csv` — домашки HW1..HW6
- `lessons_v2.csv` — лекции и R-роллы по неделям
- `skills_v2.csv` — навыки S01..S10 с уровнями L1/L2/L3
- `assets_v2.csv` — артефакты курса

CSV: UTF-8, comma-separated, `"` для значений с запятой, header в первой строке. Multi-value cells через `|` (например `S01|S03|S07`).

**Старые таблицы v1** живут в `archive/tables/` (`assets.csv`, `assignments.csv`, `lessons.csv`, `skills.csv`, `research_map.csv`). Не путать с v2 — у них другая программа (n8n, 8 недель).

---

## Active work zone: VC_Bootcamp/

Текущая активная работа происходит в `VC_Bootcamp/` — самодостаточный пакет v2 (полностью переработанная программа на Claude Code, deployed на https://bootcamp-v2.vercel.app). Это live-источник истины для команды на запуск 12 мая 2026. Старая 8-недельная n8n-программа заморожена в [`archive/`](archive/README.md) для исторической справки.

**Структура VC_Bootcamp/:**
- `00_INDEX.html` (= `index.html` для Vercel) — главная страница с табами + **трекер задач команды на Redis** (real-time shared state через `/api/state`)
- `01_PROGRAM.html` ... `09_CONTEXT_CATALOG.html` — табы программы
- `boards/W{N}/` — Excalidraw-доски для live-сессий (`.excalidraw` JSON). [Просмотр в GitHub](https://github.com/dkoraitest/ai-agent-bootcamp/tree/main/VC_Bootcamp/boards). Коллеги клонируют репо, открывают `.excalidraw` в Excalidraw-Z локально, правки коммитят в Git.
- `api/state.js` — serverless function для трекера (Vercel Marketplace Redis)
- `*.csv` — машиночитаемые таблицы skills/assignments/lessons/assets

**Проектная правда:** старая 8-недельная n8n-программа застыла в `archive/docs/current/` (доступна для справки). Актуальный план жизни — в `VC_Bootcamp/` (особенно в `01_PROGRAM.html`, трекере на главной, и `teaching_kits/W{N}/`).

## Workflow с командой

При работе над запуском буткемпа (после 28 апреля 2026 — стартовая фаза производства):

1. **Источник правды для задач** — трекер на главной `https://bootcamp-v2.vercel.app/` (real-time через Redis). НЕ заводить параллельные MD-файлы с задачами и планами производства — будут устаревать. Расширять только трекер.

2. **Программа сессий** — анкер для всех артефактов в `01_PROGRAM.html`. Каждый артефакт (доска, ролик, шаблон, HW) привязан к конкретной неделе + сессии (Лайв 1 .. Лайв 12) + блоку 15-мин тайминга.

3. **Per-step движение** — двигаемся по одной задаче. Идём от программы Лайв 1 → определяем что нужно для каждого 15-мин блока → создаём → отмечаем Done в трекере. НЕ генерим bulk-артефакты вперёд.

4. **Excalidraw-доски** — генерируются Claude Code через skill `~/.claude/skills/excalidraw-diagram/`. Каждая доска — `.excalidraw` JSON в `boards/W{N}/`, рендерится через `references/render_excalidraw.py` (uv + playwright) и валидируется визуально (render → view → fix loop). После генерации — `git push` в [GitHub-репо](https://github.com/dkoraitest/ai-agent-bootcamp). Коллеги делают `git pull` и открывают в Excalidraw-Z.

5. **Видео-стратегия** — split: концепт-роллы (R1.1, R1.2, R1.3 и т.п.) автогенерим (слайды + voice), action-роллы (R2.1 vibe coding, R2.5 параллельные варианты и т.п.) пишет user живьём.

6. **Гибкость** — задачи в трекере будут МЕНЯТЬСЯ по ходу. Это норма — обновляем там же, добавляем новые подзадачи когда всплывают.

## Git & Deploy

**Репозиторий:** https://github.com/dkoraitest/ai-agent-bootcamp (private).

В Git попадают: `VC_Bootcamp/`, `archive/`, `CLAUDE.md`, `README.md`. Исключены (`.gitignore`): `intake/` (28 GB), `active/`, `tmp/`, `.env*`, `*.mp4`.

После создания/обновления контента:
```bash
git add VC_Bootcamp/
git commit -m "описание изменений"
git push
```

Деплой на Vercel:
```bash
cd VC_Bootcamp
cp 00_INDEX.html index.html  # синхронизировать перед деплоем
vercel --yes --prod
```

Project: `bootcamp-v2` · scope: `dkoraitest-8324s-projects`. Redis: `redis-red-bucket`.

**Для коллег:** clone → open `.excalidraw` в Excalidraw-Z → edit → commit → push.
