'use strict';
// Exam-style practice (Module IV workspace page "m2examstyle"). It shows the 5 practice problems posted for the
// final, then new problems built the same way: a difficulty out of 10, four real course terms or results as options,
// and an answer key that says why the answer is right and why each wrong answer tempts people.
// Data: psyc301-exam-style-data.js, built by authoring/psyc301/exam-style/build.py.
(() => {
 const D=window.PSYC301_EXAM_STYLE,P=window.PsycModule3,F=window.PsycModule4;
 if(!D||!P||!F||typeof secondScreen!=='function'||typeof nav!=='function')return;
 const VIEW='m2examstyle',open=()=>P.scope()===4,LETTERS='ABCD';
 const BANDS=[['all','All difficulties'],['2-4','Easier · 2 to 4'],['5-6','Middle · 5 to 6'],['7-8','Hard · 7 to 8'],['9-10','Hardest · 9 to 10']];
 const band=d=>d<=4?'2-4':d<=6?'5-6':d<=8?'7-8':'9-10';
 const st=()=>{const o=state.examStyle=state.examStyle||{};o.picked=o.picked||{};for(const [k,v] of [['collection','all'],['level','all'],['order','ladder'],['show','all'],['seed',1]])if(o[k]===undefined)o[k]=v;return o};
 const number=id=>moduleBy(id)?.lectureNumber||'';
 const title=id=>moduleBy(id)?.title||'';
 const all=[...D.posted,...D.problems],byId=new Map(all.map(q=>[q.id,q]));
 const collections=[...new Set(D.problems.map(q=>q.module))].sort((a,b)=>Number(number(a))-Number(number(b)));
 const rand=seed=>()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
 const filtered=()=>{
  const o=st();let list=D.problems.filter(q=>(o.collection==='all'||String(q.module)===String(o.collection))&&(o.level==='all'||band(q.difficulty)===o.level));
  if(o.show==='open')list=list.filter(q=>o.picked[q.id]===undefined);
  if(o.show==='missed')list=list.filter(q=>o.picked[q.id]!==undefined&&o.picked[q.id]!==q.correct);
  if(o.order==='ladder')list=[...list].sort((a,b)=>a.difficulty-b.difficulty||Number(number(a.module))-Number(number(b.module)));
  if(o.order==='shuffle'){const r=rand(o.seed);list=list.map(q=>[r(),q]).sort((a,b)=>a[0]-b[0]).map(x=>x[1])}
  return list;
 };
 const pick=(key,label,choices)=>`<label>${label} <select data-es-set="${key}">${choices.map(([v,l])=>`<option value="${esc(String(v))}"${String(st()[key])===String(v)?' selected':''}>${esc(l)}</option>`).join('')}</select></label>`;
 function card(q,n){
  const chosen=st().picked[q.id],done=chosen!==undefined,right=chosen===q.correct;
  const opts=q.options.map((x,i)=>{const cls=!done?'':i===q.correct?' es-right':i===chosen?' es-wrong':' es-dim';return `<button class="es-opt${cls}" data-es-pick="${esc(q.id)}" data-es-i="${i}"${done?' disabled':''}><b>${LETTERS[i]}.</b> ${esc(x)}</button>`}).join('');
  const traps=Object.entries(q.traps).sort().map(([i,t])=>`<li><b>${LETTERS[i]}.</b> ${esc(t)}</li>`).join('');
  const key=done?`<div class="es-key"><p class="es-verdict ${right?'es-ok':'es-no'}">${right?'Correct.':`Not this one. The answer is ${LETTERS[q.correct]}.`}</p><p>${esc(q.explain)}</p><p class="es-h">Why the other answers tempt people</p><ul>${traps}</ul><p class="row"><button class="tiny" data-module="${q.module}">Open collection ${esc(number(q.module))}</button><button class="tiny" data-es-again="${esc(q.id)}">Try this one again</button></p></div>`:'';
  return `<div class="card es-card" id="es-${esc(q.id)}"><p class="es-meta"><span class="qa-tag">${n}</span><span class="es-diff es-b${band(q.difficulty)}">Difficulty ${q.difficulty}/10</span><span class="es-col">Collection ${esc(number(q.module))} · ${esc(q.topic)}</span>${done?`<span class="es-move">${esc(D.moves[q.move]||'')}</span>`:''}</p><p class="es-stem">${esc(q.stem)}</p><div class="es-opts">${opts}</div>${key}</div>`;
 }
 function page(){
  const o=st(),list=filtered(),scored=D.problems.filter(q=>o.picked[q.id]!==undefined),correct=scored.filter(q=>o.picked[q.id]===q.correct).length;
  const postedDone=D.posted.filter(q=>o.picked[q.id]!==undefined).length;
  const how=`<details class="guide es-how"><summary>How these problems are built, and what the posted set suggests</summary><p>Each posted problem has a difficulty out of 10. The difficulty comes from how much thinking the question needs, not from rare facts.</p><ul>${D.ladder.map(([b,t])=>`<li><b>${esc(b)}.</b> ${esc(t)}</li>`).join('')}</ul><p class="es-h">What the posted set suggests for the final</p><ul>${D.suggests.map(t=>`<li>${esc(t)}</li>`).join('')}</ul></details>`;
  return `<span class="tag">MODULE IV · CUMULATIVE FINAL</span>${secondScope()}<p class="m4-eyebrow">PRACTICE</p><h1>Exam-style practice problems</h1><p>The five practice problems posted for the final come first. After them come ${D.problems.length} new problems built the same way, across every collection of Modules II and III. Choose an answer to see whether it is right, why, and why each other answer tempts people.</p>
  <div class="notice">${scored.length} of ${D.problems.length} new problems answered · ${correct} correct${scored.length?` (${Math.round(100*correct/scored.length)}%)`:''} · ${postedDone} of ${D.posted.length} posted problems answered <button class="tiny" data-es-clear>Clear my answers</button></div>
  ${how}
  <h2 class="aid-h">The five posted practice problems <span class="qa-count">difficulty 3 to 10</span></h2>${D.posted.map((q,i)=>card(q,'Posted '+(i+1))).join('')}
  <h2 class="aid-h">New problems built the same way <span class="qa-count">${list.length} shown</span></h2>
  <div class="row aid-bar">${pick('collection','Collection',[['all','All collections'],...collections.map(id=>[id,title(id)])])}${pick('level','Difficulty',BANDS)}${pick('order','Order',[['ladder','Easiest first'],['collection','By collection'],['shuffle','Shuffled']])}${pick('show','Show',[['all','All problems'],['open','Not yet answered'],['missed','The ones I missed']])}${o.order==='shuffle'?'<button class="tiny" data-es-shuffle>Shuffle again</button>':''}</div>
  ${list.map((q,i)=>card(q,i+1)).join('')||'<p class="quiet">No problems match these choices.</p>'}`;
 }
 const beforeScreen=secondScreen;
 secondScreen=function(){
  if(view===VIEW&&!open())view='m2guide';
  if(view===VIEW)return page();
  return beforeScreen.apply(this,arguments);
 };
 const beforeNav=nav;
 nav=function(){
  const result=beforeNav.apply(this,arguments);
  if(open()){const side=document.querySelector('#workspaceNav'),at=v=>side?.querySelector('[data-view="'+v+'"]');const a=at('m2first');if(a&&!at(VIEW))a.insertAdjacentHTML('afterend',`<button data-view="${VIEW}" class="${view===VIEW?'active':''}">Exam-style practice problems</button>`)}
  return result;
 };
 const beforeHome=F.home;
 F.home=function(){return beforeHome.apply(this,arguments).replace('<button data-view="m2review">',`<button data-view="${VIEW}">Exam-style practice problems</button><button data-view="m2review">`)};
 const keep=fn=>{const y=window.scrollY;fn();save();render();window.scrollTo(0,y)};
 document.addEventListener('change',e=>{const el=e.target;if(!el.matches?.('[data-es-set]'))return;keep(()=>{st()[el.dataset.esSet]=el.value})});
 document.addEventListener('click',e=>{
  const b=e.target.closest('[data-es-pick],[data-es-again],[data-es-clear],[data-es-shuffle]');if(!b)return;
  if(b.dataset.esPick){const q=byId.get(b.dataset.esPick);if(q)keep(()=>{st().picked[q.id]=Number(b.dataset.esI)});return}
  if(b.dataset.esAgain){keep(()=>{delete st().picked[b.dataset.esAgain]});return}
  if(b.hasAttribute('data-es-shuffle')){keep(()=>{st().seed=1+Math.floor(Math.random()*2147483000)});return}
  if(b.hasAttribute('data-es-clear')&&confirm('Clear every answer on this page?'))keep(()=>{st().picked={}});
 });
 const style=document.createElement('style');
 style.textContent='.es-card{margin:14px 0}.es-meta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 8px;font-size:13px}.es-diff{font-weight:800;padding:2px 8px;border-radius:999px;border:1px solid currentColor}.es-b2-4{color:#2f7d4f}.es-b5-6{color:#8a6d00}.es-b7-8{color:#b25a00}.es-b9-10{color:#b3261e}.es-col{opacity:.75}.es-move{font-style:italic;opacity:.75}.es-stem{font-weight:600;line-height:1.5}.es-opts{display:grid;gap:8px;margin:10px 0}.es-opt{text-align:left;white-space:normal;line-height:1.4;padding:10px 12px}.es-opt b{margin-right:6px}.es-opt[disabled]{cursor:default;opacity:1}.es-right{border:2px solid #2f7d4f!important;background:rgba(47,125,79,.12)!important}.es-wrong{border:2px solid #b3261e!important;background:rgba(179,38,30,.10)!important}.es-dim{opacity:.6!important}.es-key{border-top:1px solid rgba(127,127,127,.3);margin-top:10px;padding-top:8px}.es-verdict{font-weight:800}.es-ok{color:#2f7d4f}.es-no{color:#b3261e}.es-h{font-weight:700;margin:12px 0 4px}.es-key li,.es-how li{margin:6px 0}';
 document.head.append(style);
 window.PsycExamStyle={count:all.length};
})();
