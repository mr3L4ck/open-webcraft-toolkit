// globalSetup: ensure the results/ directory exists so the per-project JSON
// reporters can write part2-<project>.json. No-op otherwise.
const fs = require('node:fs');
const path = require('node:path');

module.exports = function globalSetup() {
  const resultsDir = path.join(__dirname, 'results');
  fs.mkdirSync(resultsDir, { recursive: true });
};
