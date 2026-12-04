// Executes every engine-level test case and records actual results.
// Usage: node test-execution/run.js   (after: python tools/build.py --export)
const fs = require('fs');
const path = require('path');

const { engine, cases } = JSON.parse(fs.readFileSync(path.join(__dirname, 'executable_cases.json'), 'utf8'));
const lib = require(path.join(__dirname, '..', engine));

const results = cases.map(c => {
  let actual, status;
  try {
    actual = lib[c.fn](...c.args);
    status = JSON.stringify(actual) === JSON.stringify(c.exp) ? 'Pass' : 'Fail';
  } catch (e) { actual = 'ERROR: ' + e.message; status = actual === c.exp ? 'Pass' : 'Fail'; }
  return { id: c.id, actual, status };
});

fs.writeFileSync(path.join(__dirname, 'results.json'), JSON.stringify(results, null, 2));
const passed = results.filter(r => r.status === 'Pass').length;
console.log(`Executed ${results.length} | Passed ${passed} | Failed ${results.length - passed}`);
results.filter(r => r.status === 'Fail').forEach(r => console.log('FAIL', r.id, JSON.stringify(r.actual)));
