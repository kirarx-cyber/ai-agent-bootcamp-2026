# Teaching Kits

Папка с теоретической частью буткемпа по неделям. Из неё вырастает всё остальное:

1. **Доски Excalidraw** (`VC_Bootcamp/boards/W{N}/`, [GitHub](https://github.com/dkoraitest/ai-agent-bootcamp/tree/main/VC_Bootcamp/boards)) — визуальные аргументы строятся по разделам теории. Синхронизация через Git, просмотр/редактирование в Excalidraw-Z.
2. **Спич спикера** — настольный план на 90-мин лайв с тайминг-якорями и ключевыми цитатами.
3. **Материал для подготовки спикера** — что прочитать, что посмотреть, какие демо собрать.
4. **Домашка** (`tables/assignments_v2.csv` + бриф) — задания строятся как Self-фаза worked → partial → self.

## Структура одной недели

```
teaching_kits/W{N}/
├── theory.md            ← главный документ: теория всей недели по блокам программы
├── speaker_brief.md     ← настольный план обоих лайвов (Вт + Чт), один файл
├── board_briefs.md      ← заметки к каждой доске для команды (тренер · ассистент · SMM)
├── homework_brief.md    ← основа для HW{N} (адресовано студенту + тренеру)
├── r_rolls.md           ← сценарии R-роллов недели для записи (pre-watch + соцсети)
└── sources.md           ← карта: какие части локального корпуса использованы
```

## Откуда берём материал

Корпус сформирован в `active/content_research/` (см. [MANIFEST](../../active/content_research/MANIFEST.md)):
- 12 GitHub-репо (Anthropic, OpenAI, Microsoft, HuggingFace, LangChain, Mistral, Llama)
- 5 PDF/HTML (Google whitepapers, Anthropic AI Fluency, Building Effective Agents, Effective Context Engineering)

`sources.md` каждой недели маппит конкретные файлы корпуса → секции теории.

## Принцип per-step

Двигаемся неделя за неделей. Внутри недели — сначала `theory.md` целиком, потом из неё вытягиваем speaker briefs, board briefs, homework. **Не генерим bulk-артефакты вперёд.**

## Статус

| Неделя | theory | speaker | boards | homework | board_briefs | r_rolls |
|---|---|---|---|---|---|---|
| W1 — AI mindset + Chat→Cowork | ✅ | ✅ | ✅ 6 досок | ✅ | ✅ | ✅ R1.1–R1.4 |
| W2 — Vibe coding в Claude Code | — | — | — | — | — | — |
| W3 — Context Engineering + Skills | — | — | — | — | — | — |
| W4 — MCP / RAG / n8n | — | — | — | — | — | — |
| W5 — Доменные кейсы | — | — | — | — | — | — |
| W6 — Production + Демо | — | — | — | — | — | — |
