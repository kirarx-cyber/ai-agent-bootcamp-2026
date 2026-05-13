// auth_setup.js — Один раз. Открывает Chromium, ждёт пока ты залогинишься в Claude.ai,
// сохраняет storageState (cookies + localStorage) для использования в make_tutorial.js
//
// Запуск:    node auth_setup.js
// После:     production/auth/claude_state.json существует и переиспользуется

const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const ROOT = path.resolve(__dirname, '..');
const AUTH_DIR = path.join(ROOT, 'auth');
const STATE_FILE = path.join(AUTH_DIR, 'claude_state.json');

(async () => {
  if (!fs.existsSync(AUTH_DIR)) fs.mkdirSync(AUTH_DIR, { recursive: true });

  const browser = await chromium.launch({ headless: false });
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await context.newPage();

  console.log('→ Открываю Claude.ai. Залогинься в открывшемся окне.');
  console.log('   После того, как увидишь главную страницу с чатом — нажми Enter в этом терминале.');

  await page.goto('https://claude.ai/');

  process.stdin.setRawMode(true);
  process.stdin.resume();
  await new Promise((resolve) => process.stdin.once('data', resolve));
  process.stdin.setRawMode(false);
  process.stdin.pause();

  await context.storageState({ path: STATE_FILE });
  console.log('✓ Сохранил state →', STATE_FILE);

  await browser.close();
})();
