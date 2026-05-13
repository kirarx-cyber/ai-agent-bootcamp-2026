# AI Agent Bootcamp v2 · план для команды

Полный пакет документации программы (6 недель, Claude Code) + встроенный трекер задач для распределения работы.

**GitHub:** https://github.com/dkoraitest/ai-agent-bootcamp
**Дашборд:** https://bootcamp-v2.vercel.app

## Содержимое

| Файл | Что внутри |
|---|---|
| `00_INDEX.html` | **Главная страница** — табы между всеми блоками + трекер задач команды |
| `01_PROGRAM.html` | Программа 6 недель с тайминговой сеткой и pedagogy-аннотациями |
| `02_SKILL_MATRIX.html` | 10 навыков × 3 уровня |
| `03_ASSIGNMENTS.html` | 6 HW + рубрики |
| `04_ENGAGEMENT.html` | 5 механик удержания + календарь |
| `05_INTERACTIVITY.html` | Геймификация (points / badges / quests) |
| `06_PACKAGING.html` | Cohort + Self-Paced + 4 tier |
| `07_METHODOLOGY_AUDIT.html` | Методологическая призма |
| `08_GAP_ANALYSIS.html` | Сравнение с Vibe Academy 2.0 |
| `*.csv` | Машиночитаемые таблицы skills / assignments / lessons / assets |
| `boards/W{N}/` | Excalidraw-доски для лайвов (`.excalidraw` JSON) — [просмотр в GitHub](https://github.com/dkoraitest/ai-agent-bootcamp/tree/main/VC_Bootcamp/boards) |
| `teaching_kits/W{N}/` | Теория, speaker briefs, board briefs по неделям |

## Работа с досками (Excalidraw)

Доски генерируются Claude Code, живут в `boards/W{N}/`, синхронизируются через Git.

**Для соавторов (тренеры, ассистенты):**
```bash
git clone https://github.com/dkoraitest/ai-agent-bootcamp.git  # один раз
git pull                                                         # перед работой
# открыть .excalidraw в Excalidraw-Z → отредактировать → сохранить
git add boards/ && git commit -m "правки W1-L1-1" && git push
```

**Для участников курса** — ссылка на excalidraw.com с URL файла:
```
https://excalidraw.com/#json=https://bootcamp-v2.vercel.app/boards/W1/W1-L1-1_three-tiers-claude.excalidraw
```

## Деплой на Vercel (5 минут)

### Через Vercel CLI (быстрее)

```bash
# 1. Установить CLI (если нет)
npm install -g vercel

# 2. Из этой папки
cd "VC_Bootcamp"

# 3. Деплой
vercel

# При первом запуске Vercel задаст несколько вопросов:
# - Set up and deploy? → Y
# - Which scope? → выбрать свой аккаунт
# - Link to existing project? → N
# - Project name? → bootcamp-v2 (или своё)
# - Directory? → . (текущая)
# - Override settings? → N

# Получите URL вида https://bootcamp-v2-xxx.vercel.app
```

### Через GitHub + Vercel UI

Репо уже создано: https://github.com/dkoraitest/ai-agent-bootcamp

1. На [vercel.com](https://vercel.com) → "Add New Project" → импорт из GitHub
2. **Framework Preset:** Other (статика)
3. **Root Directory:** `VC_Bootcamp`
4. **Output Directory:** оставить пустым
5. Deploy

После деплоя поделитесь URL с командой. Главная страница — `00_INDEX.html` (или просто корневой `/`).

### Как сделать `00_INDEX.html` главной (`/`)

Vercel по умолчанию открывает `index.html`. Простой способ:

```bash
cp 00_INDEX.html index.html
```

Или добавить `vercel.json`:

```json
{
  "rewrites": [
    { "source": "/", "destination": "/00_INDEX.html" }
  ]
}
```

## Как пользоваться трекером задач

На вкладке **"00 Главная + Задачи"** есть блок **"📋 Задачи команды на запуск"** — ~50 задач, разбитых по 5 категориям:

- 📹 **Запись коротких роликов** (~25 шт. — R1.1 до R6.5)
- 📄 **Шаблоны и артефакты** (CLAUDE.md, hooks, SKILL.md, etc.)
- 🚀 **Pre-launch операции** (Telegram, LMS, гости)
- 📢 **Маркетинг и продвижение**
- 📚 **Материалы и контент**

### Что умеет

- **Поставить статус** (К работе / В работе / Готово / Блок)
- **Назначить ответственного** (имя в поле owner)
- **Заметки / ссылки** для каждой задачи
- **Фильтры** по категории + "Мои задачи"
- **Поиск** по названию/заметке
- **Стата** в реальном времени: всего / к работе / в работе / готово

### Как работает синхронизация (real-time)

Состояние трекера хранится в **Redis (Vercel marketplace)** — все видят одну и ту же версию.

✅ Каждое изменение синхронизируется в облако через ~1 сек (debounce)
✅ Polling раз в 8 сек — изменения коллег появляются автоматически
✅ Индикатор синхронизации справа от названия "Задачи команды"
✅ Виден последний редактор: "Синхр. 12 сек назад · Дима"

### Что увидит каждый участник

При первом открытии:
1. Спросят имя (сохраняется в браузере, можно поменять кнопкой 👤)
2. Подтянет общее состояние из Redis
3. Любое изменение → автосейв через 0.8 сек → у других подтянется через 8 сек

### Индикатор синхронизации

| Состояние | Значит |
|---|---|
| 🟢 Синхр. N сек назад | Подключено, всё ок |
| 🔵 Сохранение... | Идёт push (после изменения) |
| 🔴 Офлайн | Нет связи с API; изменения накопятся, push retry на следующее изменение |

### Архитектура

- **Frontend:** статический HTML с polling (`fetch /api/state` каждые 8 сек)
- **API:** `/api/state.js` — serverless function на Vercel
- **Storage:** Redis на Vercel Marketplace (provisioned: `redis-red-bucket`)
- **Конфликты:** last-write-wins; локально набираемое поле защищено от перезаписи polling'ом

### Дашборд Redis

https://vercel.com/dkoraitest-8324s-projects/bootcamp-v2 → Storage tab → `redis-red-bucket`

Там можно посмотреть размер, использование, очистить хранилище если что-то пошло не так.

## Что дальше

Команде на старт:

1. **Распределить** задачи в трекере — особенно P0 ролики (R1.1, R1.2, R1.3, R2.1, R2.3, R3.1, R3.2, R3.4, R3.5, R4.1, R4.2, R4.3, R4.5, R5.1, R5.2, R5.3, R5.5, R6.1, R6.2, R6.5) и pre-launch (PRE-001 до PRE-010)
2. **Изучить** программу `01_PROGRAM.html` — особенно тайминг сессий и worked-example sequences
3. **Запланировать** запись роликов на ближайшие 2-3 недели
4. **Настроить** канал когорты + LMS до 28 апреля
5. **Открытие записи** (Early Bird) — 14 апреля, за месяц до старта

Старт когорты: **12 мая 2026**.

---

Источники методологии: `docs/current/11_PEDAGOGY.md`
Анализ исходных видео: `intake/yt/deep_analysis/` (12 видео)
