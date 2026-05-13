# W1 · Теория · AI mindset + Chat → Cowork

> Якорь недели: «вы пришли не учиться, вы пришли работать иначе». К концу W1 у каждого участника развёрнут Cowork и одна автоматизация под рутинную задачу из его реальной работы. См. [01_PROGRAM.html#w1](../../01_PROGRAM.html#w1).

## 0. Контур недели

| Лайв | День | Тема | Главный сдвиг |
|---|---|---|---|
| Лайв 1 | Вт · 90 мин | AI Mindset: новая работа в эпоху агентов | от «AI отвечает» → к «AI делает по моей рутине» |
| Лайв 2 | Чт · 90 мин | Переход в Cowork: AI, который делает | первый агент в эфире, на твоей задаче |

Pedagogy framing: Merrill Activation + Demonstration. Andragogy hook — need-to-know через личную рутину. Drop-on-W2 митигация — успех уже к концу W1 (HW1 = развёрнутый Cowork + работающая автоматизация).

Outcome (week-level end-state): развёрнут Cowork, есть 1 работающая автоматизация под рутинную задачу. Observable: участник делится скрином/видео в группе.

---

## 1. AI Mindset: эра агентов (Лайв 1, блок 0–15)

### Главная идея для слайда

Мы не учим работать с AI как с инструментом. Мы учим **перераспределять работу** между человеком и AI. Это сдвиг от вопроса «как мне написать промпт» к вопросу «что я могу делегировать сегодня».

### Опорный фреймворк: Anthropic 4D (AI Fluency)

Из `active/content_research/courses/pdfs/anthropic_ai_fluency_cheat_sheet.pdf`:

> **AI Fluency — the ability to work with AI systems in ways that are effective, efficient, ethical, and safe.** Includes practical skills, knowledge, insights, and values that help you adapt to evolving AI technologies.
>
> **The 4Ds:** Delegation · Description · Discernment · Diligence.

Кратко на слайд:

- **Delegation** — что делать самому, что отдать AI (Problem / Platform / Task awareness).
- **Description** — как объяснить AI задачу (Product / Process / Performance description). ← **это якорь блока 45–60 (Stage + Task + Rules).**
- **Discernment** — как оценить, что AI вернул (Product / Process / Performance discernment).
- **Diligence** — за результат отвечает человек, не AI (Creation / Transparency / Deployment).

### Три режима взаимодействия (для тон-сеттинга)

Тоже из cheat sheet:

- **Automation** — AI выполняет конкретную задачу по чёткой инструкции человека.
- **Augmentation** — человек и AI работают как thinking partners, итеративно.
- **Agency** — человек настраивает AI работать самостоятельно от его имени, в т.ч. взаимодействуя с другими людьми/AI.

В W1 мы стартуем с Augmentation (Cowork = thinking partner, который делает) и анонсируем Agency как W2–W6 траекторию.

### Что НЕ говорим в Лайв 1

- Не углубляемся в Discernment/Diligence (это W7 — Eval + Production).
- Не объясняем, как устроен LLM внутри (transformer, parameters, scaling laws — оставляем cheat sheet'у как pre-watch).

### Источники

- Anthropic AI Fluency cheat sheet PDF: `active/content_research/courses/pdfs/anthropic_ai_fluency_cheat_sheet.pdf` (CC BY-NC-SA 4.0, 2025).
- Курс полностью: <https://anthropic.skilljar.com/ai-fluency-framework-foundations> (для подготовки спикера, не для студентов).

---

## 2. Три эры LLM: Chat → Cowork → Code (Лайв 1, блок 15–30, доска W1-L1-2)

### Главная идея

Один и тот же запрос ведёт себя радикально по-разному в трёх продуктах: Claude.ai (Chat), Claude Cowork, Claude Code. Это не разные модели — это разная **степень autonomy** AI на твоей задаче.

| Уровень | Что делает AI | Кто делает работу руками | Когда выбираем |
|---|---|---|---|
| **Chat** (Claude.ai) | Отвечает текстом / артефактом | Человек копирует, применяет | Разовые задачи, генерация черновиков, объяснения |
| **Cowork** (Claude Cowork) | Открывает браузер, ищет, читает, пишет файлы — на твоей машине / в твоём контексте | AI запускает действия, человек наблюдает и корректирует | Многошаговые рутины, ресёрч, парсинг, заполнение шаблонов |
| **Code** (Claude Code) | Полноценный agentic dev — пишет, тестирует, коммитит | Преимущественно AI; человек ставит задачи и принимает результат | Разработка, автоматизация, любая задача с файлами и tools |

Это и есть «три эры LLM», на которые ссылается W1 (frame Riley Brown). На доске [`W1-L1-2`](../../boards/W1/W1-L1-2_three-eras-of-llm.excalidraw) — этот же progression в визуальной форме. Karpathy в лекции [«Software Is Changing (Again)»](https://www.youtube.com/watch?v=LCEmiRjPEtQ) описывает это как Software 1.0 / 2.0 / 3.0 — то же разделение, другая терминология.

### Опорная демо-механика

В Лайв 1 (15–30) спикер показывает **один и тот же** запрос («сделай выжимку этой 60-мин встречи и пришли в Notion») в трёх режимах:
1. Chat — отвечает текстом, человек копирует.
2. Cowork — открывает Notion, создаёт страницу.
3. Code — то же самое, но в скрипте, который теперь можно запускать ещё раз.

Это создаёт «эффект эволюции» (см. программу) — без длинных объяснений.

### Что НЕ говорим

- Не сравниваем по pricing / latency. Это R1.2 (отдельный ролик).
- Не уходим в архитектуру (MCP, agent skills) — это W3–W4.

### Источники

- Riley Brown · Claude is Taking Over · клип 0–7 мин (frame трёх эр): <https://www.youtube.com/watch?v=_5xDx_lL9fQ>
- **Andrej Karpathy · Software Is Changing (Again)** (YC AI Startup School, 2025-06-17): <https://www.youtube.com/watch?v=LCEmiRjPEtQ> — Software 1.0/2.0/3.0 трихотомия, «programming in English», vibe coding. Транскрипт: `active/content_research/youtube/karpathy/transcripts/LCEmiRjPEtQ.txt`
- **Andrej Karpathy · How I Use LLMs** (2025-02-27, 2h11m): <https://www.youtube.com/watch?v=EWvNQjAaOHw> — реальный workflow профи. Идеальный pre-watch перед Лайв 1. Транскрипт: `active/content_research/youtube/karpathy/transcripts/EWvNQjAaOHw.txt`
- **AI Jason · This vibe coding trend will DOMINATE 2026**: <https://www.youtube.com/watch?v=rlVUKdQZM6Y> — thesis про тренд, рамка для стартового манифеста.
- Anthropic Getting started with Claude.ai (5 мин): <https://www.youtube.com/watch?v=0vZ_UVLhSQQ>
- Доска: [`boards/W1/W1-L1-2_three-eras-of-llm.excalidraw`](../../boards/W1/W1-L1-2_three-eras-of-llm.excalidraw)
- Доска: [`boards/W1/W1-L1-1_three-tiers-claude.excalidraw`](../../boards/W1/W1-L1-1_three-tiers-claude.excalidraw)

---

## 3. Промпт-формула Stage + Task + Rules (Лайв 1, блок 45–60) ← ЯКОРЬ W1

### Главная идея

**Stage + Task + Rules** — это сжатая дидактическая форма блока **Description** из 4D-фреймворка. Один и тот же промпт-инжиниринг, но переупакованный в три слота, которые легко удержать в голове.

### Развёртка формулы

| Слот | Что в нём | Anthropic 4D-эквивалент | Простая проверка |
|---|---|---|---|
| **Stage** | Контекст + роль + тон. «Кто ты, для кого, в какой ситуации» | Performance Description («behavior during collaboration») | Если убрать Stage — Claude начинает с дисклеймеров и общих фраз |
| **Task** | Что конкретно сделать. Цель + входные данные + ожидаемый шаг | Product + Process Description («what + how») | Если убрать Task — Claude отвечает не на ту задачу |
| **Rules** | Формат, ограничения, чего НЕ делать | Product Description («outputs, format») + явные constraints | Если убрать Rules — формат гуляет, или Claude добавляет лишнее |

### Канонический пример (для блока 45–60)

Спикер пишет 3 промпта на трёх примерах: **отчёт**, **выжимка встречи**, **ресёрч**.

**Пример 1 — выжимка встречи:**
```
[STAGE]
Ты — ассистент руководителя продаж в B2B SaaS. Я только что вышел с 60-мин
встречи с клиентом (расшифровка ниже). Мне нужно за 5 минут понять статус
сделки и что я должен сделать на этой неделе.

[TASK]
Сделай выжимку расшифровки в формате:
1. Текущий статус сделки (1 предложение)
2. Возражения клиента (буллетами, дословно если есть)
3. Мои next steps на эту неделю (с дедлайнами)

[RULES]
- Не интерпретируй то, чего нет в расшифровке. Если данных нет — пиши «не упомянуто».
- Дедлайны бери из расшифровки, не выдумывай.
- Максимум 200 слов.

[РАСШИФРОВКА]
<...>
```

Аналогично для отчёта и ресёрча — спикер пишет в эфире, перед глазами, с пояснением каждого слота. Полные синтетические расшифровки для всех трёх демо: [`demo_transcripts.md`](demo_transcripts.md).

На доске [`W1-L1-3`](../../boards/W1/W1-L1-3_stage-task-rules.excalidraw) — визуальная формула (три колонки с определениями и примером).

### Anthropic Golden Rule (для слайда «как проверить, что промпт хороший»)

Из главы 2 интерактивного туториала:

> **Claude responds best to clear and direct instructions.** Think of Claude like any other human that is new to the job. Claude has no context on what to do aside from what you literally tell it.
>
> **Golden Rule of Clear Prompting:** покажи свой промпт коллеге. Если он запутается — Claude тоже запутается.

Это — лучшая «лакмусовая бумажка» для самопроверки в блоке 60–75 (Partial).

### Чек-лист «хорошего» промпта (для R1.1 ролик)

- ☐ Stage есть: понятно, кто Claude и для кого работает.
- ☐ Task есть: одна цель, не пять. Шаги, если их больше одного.
- ☐ Rules есть: формат вывода + что НЕ делать.
- ☐ Прошёл Golden Rule: коллега понял с первого раза.
- ☐ Если есть данные / документ — отделены маркером (например, `[РАСШИФРОВКА]` или XML-тег).

### Что НЕ говорим в W1

- Не вводим few-shot (примеры) — это W3 (Context Engineering).
- Не вводим CoT / think-first — тоже позже.
- Не вводим XML-теги как отдельную школу — упоминаем как «способ отделить данные», без углубления.
- Не сравниваем школы Anthropic vs OpenAI vs Google — это W3.

### Источники

- AI Fluency cheat sheet PDF: блок «Description / Product / Process / Performance». (Stage+Task+Rules — это парафраз этого блока.)
- Anthropic Prompting 101 video (Code w/ Claude 2025, Hannah Moran & Christian Ryan): <https://www.youtube.com/watch?v=ysPbXH0LpIE> — там та же троица в развёрнутой 8-элементной форме.
- Anthropic interactive tutorial · `Anthropic 1P/02_Being_Clear_and_Direct.ipynb` — Golden Rule.
- Anthropic interactive tutorial · `Anthropic 1P/09_Complex_Prompts_from_Scratch.ipynb` — структурированный шаблон комплексного промпта (Career Coach + Legal — взять для R1.1).
- Локальный путь: `active/content_research/courses/repos/anthropics-prompt-eng-tutorial/`

---

## 4. Делегирование рутин (Лайв 1, блок 30–45 + ролик R1.4)

### Главная идея

До формулы Stage+Task+Rules — упражнение **«что я могу делегировать сегодня»**. Это якорь Andragogy hook: студент сам приносит задачу, не мы её придумываем за него. Без этой задачи блок 60–75 (Partial — пишут промпт под СВОЮ рутину) не работает.

### Критерий «годится для AI» (на 2026-05)

Простой 3-вопросный чек, который участник применяет к каждой рутине из своего списка:

1. **Это повторяется?** (раз в неделю / месяц — да; разово — нет)
2. **Вход в основном текст / документы / web?** (да — годится; нужен физический доступ — нет)
3. **Я могу описать результат «как должно быть»?** (если не могу — сначала надо понять самому)

Если 3 «да» — рутина в short-list для W1.

### Механика блока 30–45

В тройках. Каждый выписывает 5 рутин из своей работы. Возвращаемся в общий зал, share по 1 от каждой тройки. Тренер визуально классифицирует на доске:
- ✅ годится → берём в Лайв 1 блок 60–75 + HW1
- ⚠ требует тюнинга (например, нет текстового входа — нужно подсказать инструмент)
- ❌ не годится — почему именно

### Что НЕ говорим

- Не строим персональную карту работы целиком (это инструменты типа Karma / RescueTime). Достаточно 5 рутин.
- Не считаем ROI / экономию времени — выйдет fake точность.

### Источники

- Делегация → AI Fluency cheat sheet PDF, блок «Delegation / Problem awareness / Platform awareness / Task delegation».
- Mindset «что делегировать сегодня» — VA-фреймворк, частичная адаптация.

---

## 5. Cowork как режим работы (Лайв 2, блоки 15–30 и 30–45)

### Главная идея

Chat отвечает. Cowork **делает**. Демо в Лайв 2 (15–30) — спикер открывает Cowork, формулирует «ресёрч-агента» под живую задачу, и на экране AI идёт в браузер. Это и есть «момент истины» W1 — после него участники готовы тратить вечер на свою первую автоматизацию.

### Что важно показать в демо

1. **Side-by-side с тем же запросом из Лайв 1.** Если в Лайв 1 в Chat был запрос «найди и сравни 5 поставщиков X» → теперь в Cowork тот же запрос реально открывает 5 сайтов и собирает таблицу.
2. **AI делает ошибки в эфире — не правим.** Показываем, как останавливаем, корректируем, продолжаем. Это снимает страх «у меня не получится».
3. **Промпт по формуле W1.** Тот же Stage+Task+Rules, но теперь не текстовый ответ, а действия.

### Каталог фич Claude (Лайв 2, блок 30–45)

Mini-show без погружения. Назначение — показать, что W1 — это входная точка, дальше:

- **Memory** — Claude помнит между сессиями (W3).
- **Scheduled** — задача запускается по расписанию (W4 / W6).
- **Agent Teams / Subagents** — несколько агентов под одной задачей (W5).
- **Skills** — переиспользуемые мини-компетенции (W3).
- **MCP** — подключение к твоим системам (W4).

Каждая фича — 1 предложение + где про неё подробно.

### Что НЕ говорим

- Не учим запускать Cowork под капотом (sandbox, лимиты, billing) — это в pre-watch.
- Не сравниваем с ChatGPT Operator / Gemini Computer Use в Лайв 2 — спорный contrast, отвлечёт.

### Источники

- Anthropic Getting started with Claude.ai (части про Cowork): <https://www.youtube.com/watch?v=0vZ_UVLhSQQ>
- Anthropic Building Effective Agents (для подготовки спикера, не для слайда): `active/content_research/courses/pdfs/anthropic_building_effective_agents_2024-12-19.html` — даёт язык про workflows vs agents, чтобы спикер не путался в терминах.

---

## 6. HW1 — что забираем домой (Лайв 1 wrap + Лайв 2 wrap)

### Что должен сделать участник до конца недели (вс 23:59)

1. Развернуть Cowork (минимально — поставить, авторизоваться, проверить, что работает).
2. Взять одну рутину из своего списка делегирования.
3. Написать промпт по формуле **Stage + Task + Rules**.
4. Запустить автоматизацию в Cowork.
5. Выложить в группу 30-сек видео-демо или скрин с результатом.

### Чек-лист для самопроверки

- ☐ Cowork запускается.
- ☐ Промпт по формуле Stage+Task+Rules использован (не «помоги мне с X», а полная формула).
- ☐ Автоматизация решает реальную задачу из списка делегирования (не учебную «hello world»).
- ☐ Видео/скрин выложен в группу до дедлайна.

### Что хочется увидеть в эфире сборки HW1 (Лайв 2 блок 60–75 Self)

Минимум один участник, у которого получилось «по живому» (потом фрагмент идёт в марк-материалы). Тренер + ассистент в это время работают в тройках, разблокируют.

---

## Связанные документы W1

| Документ | Статус | Описание |
|---|---|---|
| [`speaker_brief.md`](speaker_brief.md) | ✅ | Настольный план спикера на оба лайва (Вт + Чт). Единый файл. |
| [`board_briefs.md`](board_briefs.md) | ✅ | Заметки команде по 6 доскам (W1-L1-1 … W1-L2-3). |
| [`homework_brief.md`](homework_brief.md) | ✅ | HW1 для студента + тренерские разблокировки. |
| [`r_rolls.md`](r_rolls.md) | ✅ | Сценарии 4 роликов R1.1–R1.4 (pre-watch + соцсети). |
| [`demo_transcripts.md`](demo_transcripts.md) | ✅ | 3 синтетические расшифровки для worked example Лайв 1 (45–60). |
| [`sources.md`](sources.md) | ✅ | Карта: корпус (GitHub, PDF, YouTube) → секции theory.md. |

6 досок: [`boards/W1/`](../../boards/W1/) (W1-L1-1 … W1-L2-3, все ✅).
