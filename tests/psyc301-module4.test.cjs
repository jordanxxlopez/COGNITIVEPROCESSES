// Module IV (cumulative final): its own data, its script order, and the shared scripts that know scope 4.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.join(__dirname, '..');
const read = file => fs.readFileSync(path.join(root, file), 'utf8');
const load = (file, box = {window: {}}) => { vm.runInNewContext(read(file), box); return box.window; };

const own = load('psyc301-module4-data.js').FOURTH_PART;
const second = load('module2-data.js').SECOND_HALF;
const third = load('psyc301-module3-data.js').THIRD_PART;
const v22 = load('psyc301-v22-data.js').PSYC301_V22;
const c15 = load('psyc301-c15-data.js').C15_TEXT;

// The data file matches its source.
const source = JSON.parse(read('authoring/psyc301/module4/connections.json'));
assert.deepEqual(JSON.parse(JSON.stringify(own.connections)), source, 'psyc301-module4-data.js is stale; run build.py');
assert.match(own.revision, /^module4-\d+$/);
assert.equal(own.hero.title.length, 2);

// Every connection links both modules, cites real pages and follows the wording rules.
const pages = new Set([...Object.keys(v22.scripts), ...Object.keys(c15['22']).map(p => '14:' + p),
  ...third.collections.flatMap(c => c.sections.filter(s => !s.sourceOnly).map(s => c.id + ':' + s.page))]);
const banned = /\bcoworkers?\b|\bet al\b|\bthus\b|\bhence\b|\blectures?\b|\bslides?\b|\bprofessor\b|[;:—–]/i;
assert.ok(own.connections.length >= 8, 'at least eight connections');
assert.equal(new Set(own.connections.map(c => c.key)).size, own.connections.length, 'connection keys are unique');
for (const c of own.connections) {
  const ids = c.refs.map(r => Number(r.split(':')[0]));
  assert.ok(ids.some(id => second.modules.includes(id)), c.title + ': needs a Module II page');
  assert.ok(ids.some(id => third.modules.includes(id)), c.title + ': needs a Module III page');
  for (const r of c.refs) assert.ok(pages.has(r), c.title + ': no page ' + r);
  assert.ok(c.points.length >= 3 && c.points.length <= 5, c.title + ': 3 to 5 points');
  assert.equal(c.asks.length, 2, c.title + ': two questions');
  for (const text of [c.title, ...c.points, ...c.asks.flatMap(a => [a.q, a.a])]) {
    assert.ok(!banned.test(text.replace(/\*\*/g, '')), c.title + ': banned wording in "' + text.slice(0, 70) + '"');
    assert.ok(!/\bpictur(e|es|ed)\b(?! (a|an|the|that|how|what)\b)/i.test(text), c.title + ': "picture" as a noun');
  }
}

// The review guide follows the six units of the final study guide and names real pages and questions.
const guide = JSON.parse(read('authoring/psyc301/module4/review-guide.json'));
assert.equal(own.review.units.length, 6, 'six study guide units');
assert.deepEqual(JSON.parse(JSON.stringify(own.review.units.map(u => u.sections.map(x => x.title)))), guide.units.map(u => u.sections.map(x => x.title)), 'review guide is stale; run build.py');
const asked = new Set();
for (const unit of own.review.units) for (const sec of unit.sections) {
  assert.ok(sec.lines.length && sec.refs.length, sec.title + ': lines and pages');
  for (const r of sec.refs) assert.ok(pages.has(r), sec.title + ': no page ' + r);
  for (const q of sec.questions) {
    assert.ok(q.q && [...second.modules, ...third.modules].includes(q.module), sec.title + ': question');
    assert.ok(!asked.has(q.module + '|' + q.q), sec.title + ': question used twice');
    asked.add(q.module + '|' + q.q);
  }
}
assert.ok(asked.size >= 150, 'review guide questions');
for (const view of ['m2first', 'm2bytopic', 'm2review', 'm2ask', 'm2connections']) assert.ok(read('psyc301-module4.js').includes(view), view + ' page');

// Scripts load in order: Module III layer, Module I, Module IV data, Module IV layer, course focus.
const html = read('index.html');
const order = ['psyc301-module3.js', 'psyc301-module1.js', 'psyc301-module4-data.js', 'psyc301-module4.js', 'psyc301-course-focus.js', 'course-module-buttons.js'].map(f => html.indexOf('src="' + f));
assert.ok(order.every(n => n > 0), 'every Module IV script is loaded');
assert.deepEqual([...order].sort((a, b) => a - b), order, 'scripts load in order');

// Shared scripts know the fourth scope.
assert.match(read('psyc301-module3.js'), /\[1,3,4\]\.includes\(n\)&&bundle\[n\]/);
assert.match(read('psyc301-module3.js'), /bundles:bundle/);
assert.match(read('psyc301-course-focus.js'), /\[1,2,3,4\]\.includes\(requested\)/);
assert.match(read('quiz-progress.js'), /\|module4/);
assert.match(read('course-module-buttons.js'), /Module IV · Cumulative final/);
const layer = read('psyc301-module4.js');
assert.match(layer, /join\('modules'\)/, 'coverage is joined from Modules II and III, not listed by hand');
assert.ok(!/\[6,9,10,11,12,13,14,15/.test(layer), 'no hand-listed collection ids');
console.log('psyc301-module4: ok');
