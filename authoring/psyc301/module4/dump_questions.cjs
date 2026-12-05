// Lists every Q&A item Module IV can show (What you can be asked + the Q&A bank, collections 09 to 18),
// each with a short id. Used by build.py to resolve review-guide.json, and to write the list for mapping.
//   node authoring/psyc301/module4/dump_questions.cjs            -> JSON on stdout
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const root = path.join(__dirname, '..', '..', '..');
global.window = {};
for (const f of ['module2-data.js', 'psyc301-c15-data.js', 'workspace-links.js', 'psyc301-module3-data.js', 'psyc301-exam-aids-data.js', 'psyc301-qa-bank-data.js', 'psyc301-qa-v3-data.js', 'psyc301-module3-aids-data.js'])
  (0, eval)(fs.readFileSync(path.join(root, f), 'utf8'));
const W = window, scope = [...W.SECOND_HALF.modules, ...W.THIRD_PART.modules];
const id = (m, q) => crypto.createHash('sha1').update(m + '|' + q.trim()).digest('hex').slice(0, 8);
const out = [], seen = new Set();
const add = (kind, m, pages, q, a, topic) => { const k = id(m, q); if (seen.has(k) || !scope.includes(m)) return; seen.add(k); out.push({id: k, kind, module: m, pages, q: q.trim(), a, topic}); };
const LK = W.AID_LINKS || {asks: {}};
for (const a of [...W.EXAM_AIDS.ask, ...W.THIRD_AIDS.ask]) { if (!a.pages) a.pages = LK.asks[a.module + '|' + a.topic] || []; }
for (const a of [...W.EXAM_AIDS.ask, ...W.THIRD_AIDS.ask]) a.questions.forEach((q, i) => a.answers?.[i] && add('ask', a.module, a.pages, q, a.answers[i], a.topic));
for (const x of [...W.QA_BANK, ...W.THIRD_AIDS.qaBank, ...(W.QA_V3 || []).filter(x => x.module === 14 && x.kind === 'slide')]) add('bank', x.module, x.slides, x.q, x.a);
const topics = [...W.SECOND_HALF.topics, ...W.THIRD_PART.topics].map(t => ({module: t.module ?? 6, title: t.title, pages: t.pages}));
console.log(JSON.stringify({questions: out, topics}));
