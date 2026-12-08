'use strict';
// Collection 19 · Articles and Labs (Module III, source id 18): the labs and presentation papers after Exam 2.
// Its text, labels and figures live in psyc301-c19-data.js (authoring/psyc301/build_articles_labs_m3.py), which
// adds the collection to window.THIRD_PART. This script adds the version choice for the collection, keeps the figure
// beside the notes (Version 22 layout), and shows each credited figure with any playable experiment video.
// It loads after psyc301-module3.js, so it answers for this collection before the Module III controls do.
(() => {
 // C19_LABELS is a list of [key, label] pairs, so the menu keeps its order (Original first).
 const ID=18,text=window.C19_TEXT,pack=window.C19_MEDIA,ORDER=window.C19_LABELS,LABELS=ORDER&&Object.fromEntries(ORDER);
 if(!text||!pack||!LABELS||typeof versionControl!=='function'||typeof sectionHTML!=='function'||typeof sectionBullets!=='function')return;
 const KEYS=ORDER.map(([k])=>k);
 if(!LABELS[state.explanationVersions[ID]])state.explanationVersions[ID]='22';
 const beforeControl=versionControl,beforeBullets=sectionBullets,beforeSection=sectionHTML;
 const sourceId=(m,s)=>s.sourceModule??m.id;
 const choice=()=>LABELS[state.explanationVersions[ID]]?state.explanationVersions[ID]:'22';
 const plain=t=>esc(t).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>');
 const prose=t=>`<span class="psyc-v6-prose" data-v6-spoken="${esc(t.replace(/\*\*/g,''))}">${plain(t)}</span>`;
 versionControl=function(m){
  if(m.id!==ID)return beforeControl(m);
  const now=choice();
  return `<label class="explanation-version">Explanation version <select data-explanation-version="${ID}" aria-label="Explanation version for ${esc(m.title)}">${KEYS.map(k=>`<option value="${k}"${k===now?' selected':''}>${LABELS[k]}</option>`).join('')}</select></label>`;
 };
 sectionBullets=function(m,s){
  if(sourceId(m,s)!==ID||choice()==='A')return beforeBullets(m,s);
  const now=choice(),script=text[now]&&text[now][s.page];
  if(!script)throw Error('Missing collection 19 text '+now+':'+s.page);
  const follow=(now==='22'||now==='r22'||now==='23'||now==='24'||now==='30'||now==='31')?'<span class="psyc-v22-follow" hidden></span>':'';
  return script.map((b,i)=>(i?'':follow)+prose(b.text)+(b.children.length?`<ul class="psyc-v10-sub">${b.children.map(c=>`<li>${prose(c)}</li>`).join('')}</ul>`:''));
 };
 const link=(href,label)=>href?` <a href="${esc(href)}" target="_blank" rel="noopener">${label}</a>`:'';
 function videos(list){
  if(!list||!list.length)return '<p class="caption">No verified experiment video for this topic.</p>';
  return list.map(v=>`<div class="research-video c15-video"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/${esc(v.id)}" title="${esc(v.title)}" allow="accelerometer; encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe><p class="caption"><strong>${esc(v.title)}</strong><br>${esc(v.channel)}${v.note?' · '+esc(v.note):''}${link('https://www.youtube.com/watch?v='+v.id,'Open on YouTube')}</p></div>`).join('');
 }
 sectionHTML=function(m,s,n){
  const html=beforeSection(m,s,n);
  const media=m.id===ID&&pack.sections[s.page];
  if(!media)return html;
  const badge=media.kind==='related'?'<span class="c15-badge">Related published study, not the CogLab task</span><br>':'';
  const caption=`<div class="caption c15-credit">${badge}<strong>${esc(media.credit)}</strong><br>${esc(media.description)}${link(media.doi?'https://doi.org/'+media.doi:media.source,'Original research')}</div>`;
  const swapped=html.replace(/<div class="caption">Original source page[^<]*<\/div>/,()=>caption+videos(media.videos));
  if(swapped===html)console.warn('Collection 19: figure credit was not applied to page '+s.page);
  return swapped
   .replace(/alt="([^"]*)· original source page \d+"/,(all,a)=>'alt="'+a+'· '+esc(media.credit)+'"');
 };
 document.addEventListener('change',event=>{
  const el=event.target;
  if(!el.matches('[data-explanation-version]')||Number(el.dataset.explanationVersion)!==ID||!LABELS[el.value])return;
  event.stopImmediatePropagation();
  const scroll=window.scrollY;
  if('speechSynthesis'in window)window.speechSynthesis.cancel();
  state.explanationVersions[ID]=el.value;save();render();window.scrollTo(0,scroll);
  document.querySelector('[data-explanation-version="'+ID+'"]')?.focus({preventScroll:true});
 },true);
 const style=document.createElement('style');
 style.textContent='.c15-video iframe{width:100%;aspect-ratio:16/9;border:0;border-radius:8px;background:#000}.c15-credit{margin-top:8px}.c15-badge{display:inline-block;margin-bottom:4px;padding:1px 8px;border-radius:999px;font-size:.78em;font-weight:600;background:rgba(120,90,200,.15);color:inherit}';
 document.head.appendChild(style);
 window.PSYC301C19UI={choice};
 render();
})();
