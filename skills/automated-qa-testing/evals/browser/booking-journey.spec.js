// One real browser journey against the synthetic booking fixture.
// Evidence: Playwright + Chromium on 127.0.0.1, ephemeral fixture server.
const { chromium } = require('playwright');
const { spawn } = require('node:child_process');
const { setTimeout: sleep } = require('node:timers/promises');
const path = require('node:path');

const ROOT = path.resolve(__dirname, '..', '..', '..', '..');
const APP = path.join(ROOT, 'skills', 'automated-qa-testing', 'evals', 'fixtures', 'synthetic-booking-app', 'app.py');

async function startFixture() {
  const child = spawn('python', [APP, '--port', '0'], { stdio: ['ignore', 'pipe', 'inherit'] });
  const base = await new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error('fixture did not print URL in 10s')), 10000);
    child.stdout.on('data', (chunk) => {
      const m = String(chunk).match(/http:\/\/127\.0\.0\.1:(\d+)/);
      if (m) { clearTimeout(timer); resolve({ base: `http://127.0.0.1:${m[1]}`, child }); }
    });
    child.on('error', reject);
  });
  // Wait for readiness via health endpoint (no arbitrary sleeps).
  for (let i = 0; i < 50; i++) {
    try {
      const res = await fetch(base.base + '/api/health');
      if (res.ok) return base;
    } catch {}
    await sleep(100);
  }
  base.child.kill();
  throw new Error('fixture health endpoint never became ready');
}

async function main() {
  const { base, child } = await startFixture();
  const runId = Date.now().toString(36);
  const title = `Browser journey ${runId}`;
  const day = '2027-03-02';
  let browser;
  try {
    browser = await chromium.launch();
    const page = await browser.newPage();
    await page.goto(base + '/');
    await page.selectOption('#identity', 'demo-tenant-a-owner');
    await page.fill('#title', title);
    await page.fill('#booking-date', day);
    await page.click('#booking-form button[type="submit"]');
    // The success message "Booking created" is transient: the fixture client
    // sets it, then immediately awaits load(), which overwrites the status
    // with the booking count (app.py submit handler). Waiting on that
    // transient text was the source of an intermittent 5s timeout (2 pass /
    // 3 fail over 5 runs, 2026-12-16). The deterministic, persistent
    // postcondition is the booking row, which load() appends and which stays
    // until the identity changes. A fresh server store means the terminal
    // status is "1 booking(s)".
    await page.locator('#bookings li', { hasText: title + ' — ' + day }).first().waitFor({ timeout: 10000 });
    await page.getByText('1 booking(s)', { exact: true }).waitFor({ timeout: 5000 });

    // Server-side postcondition: record exists for tenant A.
    let res = await fetch(base + '/api/bookings', {
      headers: { Authorization: 'Bearer demo-tenant-a-owner' },
    });
    let body = await res.json();
    if (res.status !== 200 || !body.bookings.some((b) => b.title === title && b.date === day)) {
      throw new Error(`tenant A postcondition failed: ${res.status} ${JSON.stringify(body)}`);
    }
    // Tenant isolation through the real UI: switch identity, list must not show the new booking.
    await page.selectOption('#identity', 'demo-tenant-b-owner');
    await page.getByText('0 booking(s)', { exact: true }).waitFor({ timeout: 5000 });

    console.log('BROWSER_JOURNEY_PASS', JSON.stringify({ base, title, day }));
  } finally {
    if (browser) await browser.close();
    child.kill();
    await sleep(200);
  }
}

main().catch((err) => {
  console.error('BROWSER_JOURNEY_FAIL', err && err.message ? err.message : err);
  process.exitCode = 1;
});
