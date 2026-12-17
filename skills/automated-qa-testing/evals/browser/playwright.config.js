// Part 2 advanced QA configuration for the synthetic booking fixture.
//
// Browser engines: Chromium, Firefox and WebKit are configured as
// independent Playwright projects. WebKit support in Playwright is
// EXPERIMENTAL and is not stable Safari certification; it is run here for
// evidence, and any WebKit-specific limitation is reported rather than
// masked. One combined JSON report contains all projects; project names
// identify each engine's outcomes.
//
// Fixture lifecycle: NOT a shared webServer. Each test spawns its own loopback
// fixture server on an OS-assigned port (fresh in-memory store), which the spec
// manages and tears down. See the note in the projects block.
const fs = require('node:fs');
const path = require('node:path');

module.exports = {
  testDir: __dirname,
  // Only the Part 2 advanced spec. booking-journey.spec.js is a standalone
  // `node` script (wired to `npm test`); it is NOT a playwright/test file and
  // must not be discovered here.
  testMatch: /qa-advanced\.spec\.js$/,
  timeout: 30000,
  expect: { timeout: 5000 },
  fullyParallel: false,
  workers: 1,
  retries: 0, // flake evidence must stay visible, not auto-retried
  reporter: [
    ['list'],
    // Single JSON report; per-project (browser) outcomes are separable because
    // each suite/spec carries its project name in the JSON payload.
    ['json', { outputFile: 'results/part2-results.json' }],
  ],
  use: {
    viewport: { width: 1280, height: 800 },
    reducedMotion: 'reduce',
    trace: 'retain-on-failure',
    screenshot: 'on',
  },
  projects: [
    { name: 'chromium', use: { browserName: 'chromium' } },
    { name: 'firefox', use: { browserName: 'firefox' } },
    { name: 'webkit', use: { browserName: 'webkit' } },
  ],
  // NOTE: no webServer here. Each test spawns its OWN fixture server on an
  // OS-assigned port with a fresh in-memory store (see qa-advanced.spec.js
  // `withFreshServer`). A single shared webServer would persist records across
  // tests and, because the fixture's client restarts its idempotency sequence
  // per page load, cause cross-test 409 idempotency conflicts.
  // Ensure the results dir exists for the per-project JSON reporters.
  globalSetup: path.join(__dirname, 'ensure-results-dir.js'),
};
