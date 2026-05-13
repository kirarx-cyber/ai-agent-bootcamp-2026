// make_tutorial.js — Pilot 2 · Type B · 3-мин screencast tutorial
// Сценарий: «Memory в Claude.ai» — пользователь не нужен, всё runs autonomously
//
// Что делает:
//   1. Запускает Chromium с сохранённым auth state (после auth_setup.js)
//   2. Записывает video всей сессии (1280×720)
//   3. Проигрывает workflow по сценарию (открыть Memory, добавить факт, новый чат, тест)
//   4. Закрывает → mp4 готов в production/output/
//
// Запуск:    node make_tutorial.js
// После:     production/output/tutorial_01_memory_screencast.webm
//            (потом make_tutorial_compose.sh свяжет с voice-over в финальный mp4)

const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const ROOT = path.resolve(__dirname, '..');
const STATE_FILE = path.join(ROOT, 'auth', 'claude_state.json');
const OUTPUT_DIR = path.join(ROOT, 'output', 'tutorial_01_memory_video');

if (!fs.existsSync(STATE_FILE)) {
  console.error('✗ Нет auth state. Запусти сначала: node auth_setup.js');
  process.exit(1);
}

const wait = (ms) => new Promise((r) => setTimeout(r, ms));

// Тайминг сцен подгоняется под voice-over из tutorial_01_memory.txt
// Каждый этап начинается через указанное число секунд после старта записи.
async function workflow(page) {
  // ─── 0:00–0:15 · INTRO ───────────────────────────────
  // Просто главная страница Claude.ai, без действий
  console.log('  [0:00] на главной — даём voice-over проиграть intro');
  await wait(15_000);

  // ─── 0:15–0:35 · ПРОБЛЕМА ───────────────────────────
  console.log('  [0:15] открываем новый чат — показываем «обычную беседу»');
  // Поищем кнопку нового чата (универсальный selector)
  const newChatBtn = page.getByRole('link', { name: /new chat|новый/i }).first();
  await newChatBtn.click().catch(() => page.goto('https://claude.ai/new'));
  await wait(20_000);

  // ─── 0:35–1:00 · ОТКРЫВАЕМ MEMORY ───────────────────
  console.log('  [0:35] идём в Settings → Memory');
  // Эти селекторы могут потребовать корректировки под актуальный UI Claude.ai
  // Идея: открыть профиль → Settings, найти Memory секцию
  await page.goto('https://claude.ai/settings/profile');
  await wait(8_000);
  // Если Memory — отдельная вкладка
  const memoryLink = page.getByRole('link', { name: /memory|память/i }).first();
  if (await memoryLink.count()) {
    await memoryLink.click();
  }
  await wait(17_000);

  // ─── 1:00–1:30 · ДОБАВЛЯЕМ ФАКТ ─────────────────────
  console.log('  [1:00] добавляем факт');
  const addBtn = page.getByRole('button', { name: /add|добавить/i }).first();
  if (await addBtn.count()) {
    await addBtn.click();
    await wait(2_000);
    const textarea = page.locator('textarea').first();
    await textarea.fill('Я работаю в B2B SaaS, отвечаю за продажи. Пиши кратко и без воды.');
    await wait(3_000);
    const saveBtn = page.getByRole('button', { name: /save|сохранить/i }).first();
    if (await saveBtn.count()) await saveBtn.click();
  }
  await wait(20_000);

  // ─── 1:30–2:00 · ПРОВЕРКА ───────────────────────────
  console.log('  [1:30] открываем новый чат, тестируем');
  await page.goto('https://claude.ai/new');
  await wait(3_000);
  const promptArea = page.locator('div[contenteditable="true"], textarea').first();
  await promptArea.fill('Помоги составить email клиенту, у которого медленный отклик после демо.');
  await wait(3_000);
  // Submit (Enter or button)
  await promptArea.press('Enter').catch(() => {});
  await wait(20_000);

  // ─── 2:00–2:30 · ЛАЙФХАК (visual list) ──────────────
  // Голос объясняет 3 категории. На экране — пусть остаётся ответ Claude
  console.log('  [2:00] лайфхак-секция, voice описывает');
  await wait(30_000);

  // ─── 2:30–2:50 · ОГРАНИЧЕНИЯ (опять Memory секция) ──
  console.log('  [2:30] возвращаемся к Memory page для контекста');
  await page.goto('https://claude.ai/settings/profile');
  await wait(20_000);

  // ─── 2:50–3:00 · OUTRO ──────────────────────────────
  console.log('  [2:50] outro');
  await wait(10_000);
}

(async () => {
  if (!fs.existsSync(OUTPUT_DIR)) fs.mkdirSync(OUTPUT_DIR, { recursive: true });

  console.log('→ Запускаю browser с auth state...');
  const browser = await chromium.launch({ headless: false });
  const context = await browser.newContext({
    storageState: STATE_FILE,
    viewport: { width: 1280, height: 720 },
    recordVideo: { dir: OUTPUT_DIR, size: { width: 1280, height: 720 } },
  });
  const page = await context.newPage();

  console.log('→ Иду на claude.ai...');
  await page.goto('https://claude.ai/');
  await wait(2_000);

  console.log('→ Прогоняю workflow (≈3 мин)...');
  try {
    await workflow(page);
  } catch (err) {
    console.error('  ⚠ Ошибка в workflow:', err.message);
    console.error('  → продолжаю чтобы записать что есть');
  }

  console.log('→ Закрываю и сохраняю video...');
  await context.close();
  await browser.close();

  const files = fs.readdirSync(OUTPUT_DIR).filter((f) => f.endsWith('.webm'));
  if (files.length === 0) {
    console.error('✗ Не нашёл .webm в', OUTPUT_DIR);
    process.exit(1);
  }
  const webm = path.join(OUTPUT_DIR, files[0]);
  const finalWebm = path.join(ROOT, 'output', 'tutorial_01_memory_screencast.webm');
  fs.renameSync(webm, finalWebm);
  fs.rmdirSync(OUTPUT_DIR);

  console.log('');
  console.log('✓ Screencast записан:', finalWebm);
  console.log('');
  console.log('Дальше:');
  console.log('  ./scripts/compose_tutorial.sh   # свести screencast + voice-over в финальный mp4');
})();
