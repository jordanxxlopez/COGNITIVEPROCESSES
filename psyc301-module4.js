'use strict';
// Module IV layer: the cumulative final. Module IV owns no lecture, no notes and no questions. It is a fourth
// coverage scope for the shared workspace (PsycModule3.setScope(4)) that holds the Module II and the Module III
// collections together, so every tool (study guide, What you can be asked, Q&A, cards, contrasts, hard topics,
// core review, experiments, videos, combined notes, Test Bank, practice test, lecture quizzes, missed, sources)
// draws both modules. The lists are read from the Module II and Module III bundles when this script runs, so a
// collection added to either module later (Module III presentations, articles and labs) joins Module IV with no
// change here. The only text written for Module IV is in psyc301-module4-data.js (authoring/psyc301/module4):
// the home page words and the connections across the two modules.
(() => {
 const P=window.PsycModule3,second=window.SECOND_HALF,third=window.THIRD_PART,own=window.FOURTH_PART;
 if(!P||!P.bundles||!second||!third||!own||typeof secondScreen!=='function'||typeof versionControl!=='function')return;
 const B=P.bundles,join=k=>[...(B[2][k]||[]),...(B[3][k]||[])];
 const modules=join('modules'),questions=join('questions'),ids=new Set(modules);
 const pools=modules.map(id=>questions.filter(q=>q.module===id).length);
 // The practice test stays balanced: the same number of questions from every collection, 100 at most.
 const testSize=Math.min(100,Math.min(...pools)*modules.length);
 B[4]={modules,questions,topics:join('topics'),coreReview:join('coreReview'),experiments:join('experiments'),practiceTestSize:testSize,lectureQuizSize:B[2].lectureQuizSize,revision:own.revision};
 const TAG='MODULE IV · CUMULATIVE FINAL',open=()=>P.scope()===4;
 const list=()=>M.filter(m=>ids.has(m.id)).sort((a,b)=>modules.indexOf(a.id)-modules.indexOf(b.id));
 const name=m=>esc(m.title.replace(/^\d+ · /,''));
 const range=part=>{const n=list().filter(m=>P.moduleOf(m.id)===part).map(m=>m.lectureNumber).filter(Boolean);return n.length?n[0]+'–'+n.at(-1):''};
 const bold=t=>esc(t).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>');

 // The shared screens name Module 2 in a few labels. In Module IV those labels name the cumulative final.
 const relabel=html=>typeof html!=='string'||!open()?html:html
  .replaceAll('MODULE 2 · SECOND HALF',TAG).replaceAll('MODULE 2 · TEST BANK','MODULE IV · TEST BANK')
  .replaceAll('Module 2 · Must know','Module IV · Must know').replaceAll('Module 2 · Experiments','Module IV · Experiments')
  .replaceAll('<h1>Current practice test</h1>','<h1>Cumulative practice test</h1>')
  .replaceAll('all current Module 2 lectures','every collection of Module II and Module III')
  .replaceAll('Module 2 questions queued. Exam 1 retries remain in the archive.','Module IV questions queued. They are the same questions as in Modules II and III, so a question missed there is listed here too.')
  .replaceAll('Current second-half material · Practice covers the supplied lectures.','Cumulative final material · Practice covers the supplied lectures.')
  .replaceAll('Procedures, results, and explanations from the current lectures.','Procedures, results, and explanations from every collection of Module II and Module III.');

 // One version control for the workspace pages. Its choice is given to every collection that has that version.
 const VERSIONS=['A','6','10','12','14','16','18','20','21','22'];
 const has=(id,v)=>{
  if(v==='A')return true;
  if(P.ids.has(id)){const m=moduleBy(id);return Boolean(third.versions[v]&&third.scripts[v]&&m.sections.every(s=>s.sourceOnly||third.scripts[v][id+':'+s.page]))}
  if(id===14)return ['20','21','22'].includes(v);
  return Boolean(window['PSYC301_V'+v]?.scope?.includes(id));
 };
 const shared=()=>{const v=String(state.explanationVersions[modules[0]]||'A');return VERSIONS.includes(v)&&modules.every(id=>!has(id,v)||String(state.explanationVersions[id]||'A')===v)?v:''};
 function control(){
  const now=shared();
  return `<label class="explanation-version">Explanation version <select data-explanation-version="module4" aria-label="Explanation version for every Module IV collection">${now?'':'<option value="" selected>Each collection keeps its own version</option>'}${VERSIONS.filter(v=>third.versions[v]).map(v=>`<option value="${v}"${v===now?' selected':''}>${esc(third.versions[v])}</option>`).join('')}</select></label>`;
 }
 const beforeControl=versionControl;
 versionControl=function(m){return open()&&typeof view!=='undefined'&&view!=='module'&&!String(view).endsWith('Expanded')?control():beforeControl(m)};
 document.addEventListener('change',event=>{
  const el=event.target;
  if(!el.matches('[data-explanation-version="module4"]'))return;
  event.stopImmediatePropagation();
  if(!VERSIONS.includes(el.value))return;
  const scroll=window.scrollY;
  if('speechSynthesis'in window)window.speechSynthesis.cancel();
  for(const id of modules)if(has(id,el.value))state.explanationVersions[id]=el.value;
  save();render();window.scrollTo(0,scroll);
  document.querySelector('[data-explanation-version="module4"]')?.focus({preventScroll:true});
 },true);

 // Connections across the two modules: the one page Module IV adds.
 const refLabel=ref=>{const [id,page]=ref.split(':').map(Number),m=moduleBy(id),s=m?.sections.find(x=>x.page===page);return m&&s?esc((m.lectureNumber||'')+' · '+s.title):''};
 const part=c=>{const parts=[...new Set(c.refs.map(r=>P.moduleOf(Number(r.split(':')[0]))))].sort();return parts.map(n=>n===3?'Module III':'Module II').join(' and ')};
 function connections(){
  const done=state.essentialsDone||[];
  return `<h1>Connections across Modules II and III</h1><p>Each connection is one idea that appears in Module II and again in Module III. Read the connection, open the pages it links, then answer the questions.</p><div class="row"><button class="primary" data-view="m2guide">Open the study guide</button><button data-view="m2test">Practice current coverage</button></div>${own.connections.map((c,i)=>`<details class="guide" open><summary>${esc(c.title)}</summary><p><label><input type="checkbox" data-essential-done="m4-connection-${esc(c.key)}" ${done.includes('m4-connection-'+c.key)?'checked':''}> I can explain and apply these ideas</label></p><ul>${c.points.map(p=>`<li>${bold(p)}</li>`).join('')}</ul><p class="row">${c.refs.filter(refLabel).map(r=>`<button class="tiny" data-source="${esc(r)}">${refLabel(r)}</button>`).join('')}</p><h3 style="margin-left:16px">What you can be asked</h3>${c.asks.map(a=>`<details class="guide aid-ask"><summary>${esc(a.q)}</summary><p>${bold(a.a)}</p></details>`).join('')}</details>`).join('')}`;
 }

 const sources=()=>`<h1>Sources & coverage</h1><p>Module IV is the cumulative final module. It adds no lecture, no notes and no questions of its own. Every collection, note, question, card and contrast shown here is the same one as in Module II or Module III. Read marks, personal notes and missed questions are shared with those modules. The connections page is the only text written for Module IV, and it uses only what the notes of the two modules state. Practice questions are study material and are not a prediction of the exam.</p>${[2,3].map(n=>`<h2>${n===2?'Module II':'Module III'} · Collections ${range(n)}</h2>${list().filter(m=>P.moduleOf(m.id)===n).map(m=>`<div class="card"><h2>${esc(m.title)}</h2><p>${esc(m.file)} · ${m.sections.length} sections · ${questions.filter(q=>q.module===m.id).length} practice questions</p><button data-module="${m.id}">Open collection</button>${m.sourcePdf?` <a href="${esc(m.sourcePdf)}" target="_blank" rel="noopener">Original lecture PDF</a>`:''}</div>`).join('')}`).join('')}<p class="quiet">Current edition: ${esc(own.revision)} · ${esc(B[2].revision)} · ${esc(B[3].revision)}.</p>`;

 const beforeScreen=secondScreen;
 secondScreen=function(){
  if(view==='m2connections'&&!open())view='m2guide';
  if(open()&&view==='m2connections')return `<span class="tag">${TAG}</span>`+secondScope()+connections();
  if(open()&&view==='m2sources')return `<span class="tag">${TAG}</span>`+secondScope()+sources();
  return relabel(beforeScreen.apply(this,arguments));
 };
 const beforeModuleScreen=moduleScreen;
 moduleScreen=function(){return relabel(beforeModuleScreen.apply(this,arguments))};
 const beforeNav=nav;
 nav=function(){
  const result=beforeNav.apply(this,arguments);
  if(open()){
   const after=document.querySelector('#workspaceNav [data-view="m2explain"]')||document.querySelector('#workspaceNav [data-view="m2guide"]');
   if(after&&!document.querySelector('#workspaceNav [data-view="m2connections"]'))after.insertAdjacentHTML('afterend',`<button data-view="m2connections" class="${view==='m2connections'?'active':''}">Connections across modules</button>`);
  }
  return result;
 };

 function home(){
  const card=m=>{const read=m.sections.filter(s=>state.read.includes(m.id+':'+s.page)).length;return `<div class="card"><span class="tag">COLLECTION ${esc(m.lectureNumber)}</span><h2>${name(m)}</h2><p>${m.sections.length} sections with teaching notes, original visuals, and personal notes.</p><p>${read} of ${m.sections.length} sections marked read</p><button class="primary" data-module="${m.id}">Open collection ${esc(m.lectureNumber)}</button></div>`};
  const group=n=>`<h2 style="margin-top:26px">${n===2?'Module II':'Module III'} · Collections ${range(n)}</h2><div class="grid">${list().filter(m=>P.moduleOf(m.id)===n).map(card).join('')}</div>`;
  const all=list(),total=all.reduce((n,m)=>n+m.sections.length,0),read=all.reduce((n,m)=>n+m.sections.filter(s=>state.read.includes(m.id+':'+s.page)).length,0);
  return `<div class="hero"><span class="tag">${TAG}</span><h1>${own.hero.title.map(esc).join('<br>')}</h1><p>${esc(own.hero.text)}</p><div class="row"><button class="primary" data-view="m2guide">Open the study guide</button><button data-view="m2test">Take the cumulative practice test</button><button data-view="m2connections">Connections across modules</button></div></div>${group(2)}${group(3)}<div class="grid" style="margin-top:26px"><div class="card"><span class="tag">EXPERIMENTS, MODELS & PATIENTS</span><h2>Explain what the evidence means</h2><div class="row"><button data-view="m2cards">Experiment cards</button><button data-view="m2contrasts">Side-by-side contrasts</button><button data-view="m2qabank">Q&amp;A</button></div></div><div class="card"><span class="tag">CONNECTIONS</span><h2>Ideas that appear in both modules</h2><p>${own.connections.length} connections tie Module II to Module III, each with its pages and questions.</p><button data-view="m2connections">Open the connections</button></div><div class="card"><span class="tag">COURSE MODULES</span><h2>Every collection, in its own module</h2><p>Module IV shows the Module II and Module III collections together. Each one is also in its own module.</p><div class="row"><button data-psyc-open-module="2">Module II · Midterm 2</button><button data-psyc-open-module="3">Module III</button></div></div></div><div class="notice" style="margin-top:18px">${testSize} questions in the cumulative practice test, balanced across ${all.length} collections. ${questions.length} practice questions in the pools, each linked to its source page. ${all.length} collections · ${read} of ${total} sections marked read. Notes, read marks and missed questions are shared with Modules II and III.</div>`;
 }
 document.addEventListener('click',event=>{
  const button=event.target.closest('[data-psyc-open-module]');
  if(button)window.PsycCourseFocus?.open(Number(button.dataset.psycOpenModule));
 });

 window.PsycModule4={ids,has:id=>ids.has(id),home,testSize};
})();
