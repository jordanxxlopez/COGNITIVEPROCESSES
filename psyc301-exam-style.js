'use strict';
// Exam-style practice (Module IV workspace page "m2examstyle"). It shows the 5 practice problems posted for the
// final, then new problems built the same way: a difficulty out of 10, four real course terms or results as options,
// and an answer key that says why the answer is right and why each wrong answer tempts people.
// Data: psyc301-exam-style-data.js, built by authoring/psyc301/exam-style/build.py.
(() => {
 const D=window.PSYC301_EXAM_STYLE,P=window.PsycModule3,F=window.PsycModule4;
 if(!D||!P||!F||typeof secondScreen!=='function'||typeof nav!=='function')return;
 const VIEW='m2examstyle',open=()=>P.scope()===4,LETTERS='ABCD';
 // Same layout as the Test Bank page: one section per collection, one question card at a time with Previous and Next.
 const st=()=>{const o=state.examStyle=state.examStyle||{};o.picked=o.picked||{};o.pos=o.pos||{};if(o.collection===undefined)o.collection='all';return o};
 const number=id=>moduleBy(id)?.lectureNumber||'';
 const title=id=>moduleBy(id)?.title||'';
 const all=[...D.posted,...D.problems],byId=new Map(all.map(q=>[q.id,q]));
 const collections=[...new Set(D.problems.map(q=>q.module))].sort((a,b)=>Number(number(a))-Number(number(b)));
 const pool=id=>D.problems.filter(q=>q.module===id).sort((a,b)=>a.difficulty-b.difficulty);
 function card(deck,items,label){
  const o=st(),pos=Math.min(Math.max(0,Number(o.pos[deck])||0),items.length-1),q=items[pos];
  const chosen=o.picked[q.id],done=Number.isInteger(chosen);
  const opts=q.options.map((x,i)=>`<button class="tb-option${done&&i===q.correct?' tb-correct':''}${done&&i===chosen&&chosen!==q.correct?' tb-incorrect':''}" data-es-pick="${esc(q.id)}" data-es-i="${i}" ${done?'disabled':''}><span class="tb-letter">${LETTERS[i]}</span><span>${esc(x)}${done&&i===chosen?' <strong>· Your answer</strong>':''}${done&&i===q.correct?' <strong>· Correct</strong>':''}</span></button>`).join('');
  const traps=Object.entries(q.traps).sort().map(([i,t])=>`<li><b>${LETTERS[i]}.</b> ${esc(t)}</li>`).join('');
  return `<section class="tb-card" aria-label="${esc(label)}">
   <div class="tb-card-heading"><span class="tb-eyebrow">${esc(label)}</span><span>${pos+1} / ${items.length}</span></div>
   <p class="tb-source">Difficulty ${q.difficulty}/10 · ${esc(q.topic)}${done?' · '+esc(D.moves[q.move]||''):''}</p>
   <h3 tabindex="-1">${esc(q.stem)}</h3>
   <div class="tb-options">${opts}</div>
   ${done?`<div class="tb-feedback" role="status"><strong>${chosen===q.correct?'Correct':'Not quite'}</strong><p>Correct answer: <b>${LETTERS[q.correct]}. ${esc(q.options[q.correct])}</b></p><p>${esc(q.explain)}</p><p><b>Why the other answers tempt people</b></p><ul class="es-traps">${traps}</ul></div>`:''}
   <div class="tb-controls"><button class="tiny" data-es-move="-1" data-es-deck="${esc(deck)}" ${pos===0?'disabled':''}>← Previous</button><span>${done?'Answered':'Choose an answer'}</span><button class="tiny" data-es-move="1" data-es-deck="${esc(deck)}" data-es-max="${items.length-1}" ${pos===items.length-1?'disabled':''}>Next →</button></div>
   ${done?`<button class="tiny tb-retry" data-es-again="${esc(q.id)}">Try this question again</button>`:''}
  </section>`;
 }
 const answered=items=>items.filter(q=>Number.isInteger(st().picked[q.id])).length;
 const right=items=>items.filter(q=>st().picked[q.id]===q.correct).length;
 const section=(head,deck,items,label)=>`<section class="tb-lecture"><header><h2>${esc(head)}</h2><p>${items.length} exam-style questions · ${answered(items)} answered · ${right(items)} correct</p></header>${card(deck,items,label)}</section>`;
 function page(){
  const o=st(),f=collections.includes(Number(o.collection))?Number(o.collection):(o.collection==='posted'?'posted':'all');
  const how=`<details class="tb-extra"><summary>How these questions are built, and what the posted set suggests</summary><p>Each question has a difficulty out of 10. The difficulty comes from how much thinking the question needs, not from rare facts.</p><ul class="es-traps">${D.ladder.map(([b,t])=>`<li><b>${esc(b)}.</b> ${esc(t)}</li>`).join('')}</ul><p><b>What the posted set suggests for the final</b></p><ul class="es-traps">${D.suggests.map(t=>`<li>${esc(t)}</li>`).join('')}</ul></details>`;
  const posted=f==='all'||f==='posted'?section('Posted practice problems','posted',D.posted,'The five posted problems'):'';
  const rest=collections.filter(id=>f==='all'||f===id).map(id=>section(title(id),'c'+id,pool(id),'Exam-style practice')).join('');
  return `<span class="tag">MODULE IV · EXAM-STYLE PRACTICE</span><h1>Exam-style practice</h1><p class="tb-intro">Questions built the way the five posted practice problems are built, one collection at a time, easiest first. Each answer explains why it is right and why each other answer tempts people.</p><div class="row tb-toolbar"><label>Lecture <select data-es-set="collection"><option value="all">All lectures</option><option value="posted"${f==='posted'?' selected':''}>Posted practice problems</option>${collections.map(id=>`<option value="${id}"${f===id?' selected':''}>${esc(title(id))}</option>`).join('')}</select></label><span class="quiet">${D.posted.length} posted problems · ${D.problems.length} exam-style questions · ${answered(all)} answered</span> <button class="tiny" data-es-clear>Clear my answers</button></div>${how}${posted}${rest}`;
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
  if(open()){const side=document.querySelector('#workspaceNav'),at=v=>side?.querySelector('[data-view="'+v+'"]');const a=at('m2first');if(a&&!at(VIEW))a.insertAdjacentHTML('afterend',`<button data-view="${VIEW}" class="${view===VIEW?'active':''}">Exam-style practice</button>`)}
  return result;
 };
 const beforeHome=F.home;
 F.home=function(){return beforeHome.apply(this,arguments).replace('<button data-view="m2review">',`<button data-view="${VIEW}">Exam-style practice</button><button data-view="m2review">`)};
 const keep=fn=>{const y=window.scrollY;fn();save();render();window.scrollTo(0,y)};
 document.addEventListener('change',e=>{const el=e.target;if(!el.matches?.('[data-es-set]'))return;keep(()=>{st().collection=el.value})});
 document.addEventListener('click',e=>{
  const b=e.target.closest('[data-es-pick],[data-es-again],[data-es-clear],[data-es-move]');if(!b)return;
  if(b.dataset.esPick){const q=byId.get(b.dataset.esPick);if(q)keep(()=>{st().picked[q.id]=Number(b.dataset.esI)});return}
  if(b.dataset.esAgain){keep(()=>{delete st().picked[b.dataset.esAgain]});return}
  if(b.dataset.esMove){keep(()=>{const o=st(),k=b.dataset.esDeck;o.pos[k]=Math.max(0,(Number(o.pos[k])||0)+Number(b.dataset.esMove))});return}
  if(b.hasAttribute('data-es-clear')&&confirm('Clear every answer on this page?'))keep(()=>{st().picked={};st().pos={}});
 });
 const style=document.createElement('style');
 style.textContent='.es-traps{margin:6px 0 4px 18px}.es-traps li{margin:6px 0}';
 document.head.append(style);
 window.PsycExamStyle={count:all.length};
})();
