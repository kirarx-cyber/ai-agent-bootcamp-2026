# AI Agent Bootcamp v2

6-недельный буткемп по Claude Code для не-разработчиков (маркетинг, продажи, продукт, аналитика).

**GitHub:** https://github.com/dkoraitest/ai-agent-bootcamp (private)
**Дашборд команды:** https://bootcamp-v2.vercel.app

## Структура

```
AI Agent Bootcamp/
├── VC_Bootcamp/              ← ACTIVE: live-источник истины (v2)
│   ├── 00_INDEX.html         ← главная + трекер задач (= index.html для Vercel)
│   ├── 01_PROGRAM.html …     ← табы программы
│   ├── boards/W{N}/          ← Excalidraw-доски для лайвов (.excalidraw JSON)
│   ├── teaching_kits/W{N}/   ← теория, speaker briefs, board briefs
│   ├── production/           ← видео-pipeline (scripts, voiceovers)
│   ├── api/state.js          ← serverless Redis API для трекера
│   └── *.csv                 ← таблицы skills/assignments/lessons/assets
├── archive/                  ← застывший snapshot v1 (8 недель, n8n)
├── intake/                   ← raw research (28 GB, не в Git)
├── active/                   ← рабочие файлы сессий (не в Git)
├── tmp/                      ← scratch (не в Git)
├── CLAUDE.md                 ← инструкции для AI-ассистентов
└── .gitignore
```

## Для команды

### Первый раз

```bash
git clone https://github.com/dkoraitest/ai-agent-bootcamp.git
```

### Работа с досками

Доски лежат в `VC_Bootcamp/boards/W{N}/` — файлы `.excalidraw` (JSON).

1. `git pull` — получить свежие доски
2. Открыть `.excalidraw` файл в Excalidraw-Z (бесплатный локальный редактор)
3. Отредактировать → сохранить
4. `git add` → `git commit` → `git push`

### Участникам курса

Доски раздаются через excalidraw.com по URL:
```
https://excalidraw.com/#json=https://bootcamp-v2.vercel.app/boards/W1/W1-L1-1_three-tiers-claude.excalidraw
```

## Deploy

```bash
cd VC_Bootcamp
cp 00_INDEX.html index.html
vercel --yes --prod
```

Vercel project: `bootcamp-v2` · Redis: `redis-red-bucket`.
