/* ---------- shared helpers ---------- */
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const nf=(v,d=0)=>Number(v).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
const usd=(v,d=0)=>(v<0?'−':'')+'$'+nf(Math.abs(v),d);
const sgn=(v,d=1,suf='')=>{if(Math.abs(v)<.5*10**-d)v=0;return(v>0?'+':v<0?'−':'')+nf(Math.abs(v),d)+suf};
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function fig(el,draw){const go=()=>{const W=el.clientWidth,H=el.clientHeight;if(W&&H)draw(W,H)};const ro=new ResizeObserver(go);ro.observe(el);return go}
function onVisible(el,cb,th=.25){if(!el)return;const io=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){cb();io.disconnect()}},{threshold:th});io.observe(el)}
function countUp(el,to,o={}){const{dec=0,dur=1200,pre='',suf=''}=o;if(reduce){el.textContent=pre+nf(to,dec)+suf;return}
  const t0=performance.now();const tick=t=>{const k=Math.min(1,(t-t0)/dur),e=1-(1-k)**3;el.textContent=pre+nf(to*e,dec)+suf;if(k<1)requestAnimationFrame(tick)};requestAnimationFrame(tick)}
function rng(seed){let s=seed%2147483647;if(s<=0)s+=2147483646;return()=>(s=s*16807%2147483647,(s-1)/2147483646)}
function smooth(p){if(p.length<2)return'';let d=`M${p[0][0].toFixed(1)},${p[0][1].toFixed(1)}`;for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],e=p[i+2]||c;
  d+=`C${(b[0]+(c[0]-a[0])/6).toFixed(1)},${(b[1]+(c[1]-a[1])/6).toFixed(1)} ${(c[0]-(e[0]-b[0])/6).toFixed(1)},${(c[1]-(e[1]-b[1])/6).toFixed(1)} ${c[0].toFixed(1)},${c[1].toFixed(1)}`}return d}
const line=p=>p.map((q,i)=>(i?'L':'M')+q[0].toFixed(1)+','+q[1].toFixed(1)).join('');
async function copyText(btn,text){const old=btn.textContent;try{await navigator.clipboard.writeText(text);btn.textContent='✓ Zkopírováno'}catch(e){btn.textContent='Označ text a zkopíruj ručně'}setTimeout(()=>btn.textContent=old,1800)}

/* ---------- the pixel robot (original design) ---------- */
const ROBOT_MAP=[
'.......BB.......','.......BB.......','.......SS.......','...HHHHHHHHHH...','..HHHHHHHHHHHh..',
'.KHVVVVVVVVVVhK.','.KHVVVVVVVVVVhK.','.KHVVVVVVVVVVhK.','..HVVVVVVVVVVh..','..HHHHHHHHHHHh..',
'..HHHMmMmMmHHh..','...HHHHHHHHhh...','......NNNN......','...TTTTTTTTTt...','..TTTTTTTTTTTt..',
'..TTCCCCTTGTTt..','..TTCCCCTTrTTt..','..TTTTTTTTTTTt..','...TTTTTTTTTt...','....LL....LL....','...FFF....FFF...'];
const ROBOT_COL={B:'#ff4d6d',S:'#9aa3ad',H:'#f5a524',h:'#c97f12',K:'#9aa3ad',V:'#17191d',M:'#3a2608',m:'#8a5d16',N:'#9aa3ad',
  T:'#f5a524',t:'#c97f12',C:'#57f0ff',G:'#3ddc84',r:'#ff4d6d',L:'#9aa3ad',F:'#5d636b',A:'#c97f12'};
function robotSVG(cls=''){
  const px=(x,y,c)=>`<rect x="${x}" y="${y}" width="1.02" height="1.02" fill="${c}"/>`;
  let body='',bulb='';
  ROBOT_MAP.forEach((row,y)=>[...row].forEach((ch,x)=>{if(ch==='.')return;if(ch==='B')bulb+=px(x,y,ROBOT_COL.B);else body+=px(x,y,ROBOT_COL[ch])}));
  const arm=pts=>pts.map(([x,y],i)=>px(x,y,i===pts.length-1?'#5d636b':ROBOT_COL.A)).join('');
  const eyesO=[[4,6],[5,6],[4,7],[5,7],[10,6],[11,6],[10,7],[11,7]].map(([x,y])=>px(x,y,'#57f0ff')).join('')+px(4,6,'#c9fbff')+px(10,6,'#c9fbff');
  const eyesC=[[4,7],[5,7],[10,7],[11,7]].map(([x,y])=>px(x,y,'#57f0ff')).join('');
  return `<svg class="robot ${cls}" viewBox="-0.5 -0.5 17 22" shape-rendering="crispEdges" role="img" aria-label="Pixelový robot"><g class="bob"><g class="bulb">${bulb}</g>${body}`+
    `<g class="arm-l">${arm([[1,14],[0,15],[0,16],[0,17]])}</g><g class="arm-r">${arm([[14,14],[15,15],[15,16],[15,17]])}</g>`+
    `<g class="arm-w" style="display:none">${arm([[14,14],[15,13],[15,12],[15,11]])}</g>`+
    `<g class="eyes"><g class="eo">${eyesO}</g><g class="ec" style="display:none">${eyesC}</g></g></g></svg>`}
function wakeRobots(){
  const bots=$$('svg.robot');
  bots.forEach(svg=>{
    const eo=$('.eo',svg),ec=$('.ec',svg),aw=$('.arm-w',svg),ar=$('.arm-r',svg);
    const blink=()=>{eo.style.display='none';ec.style.display='';setTimeout(()=>{eo.style.display='';ec.style.display='none'},140);setTimeout(blink,2600+Math.random()*3200)};
    if(!reduce)setTimeout(blink,1200+Math.random()*2000);
    svg.wave=()=>{if(svg.waving)return;svg.waving=1;let n=0;const f=()=>{const up=n%2===0;aw.style.display=up?'':'none';ar.style.display=up?'none':'';if(++n<6)setTimeout(f,220);else svg.waving=0};f()};
    svg.addEventListener('click',()=>svg.wave());
  });
  window.addEventListener('pointermove',e=>{for(const svg of bots){const r=svg.getBoundingClientRect();if(!r.width)continue;
    const dx=e.clientX-(r.left+r.width/2),dy=e.clientY-(r.top+r.height*.33),d=Math.hypot(dx,dy)||1;
    const mx=d<r.width*.4?0:Math.round(dx/d*1.4),my=d<r.width*.4?0:Math.round(dy/d*1.2);
    $('.eyes',svg).setAttribute('transform',`translate(${clamp(mx,-1,1)} ${clamp(my,-1,1)})`)}},{passive:true});
}

/* ---------- terminal welcome box + agent run ---------- */
function welcomeBox(o){
  const act=o.activity.map(([t,s])=>`<div class="row"><span>${t}</span><span>${s}</span></div>`).join('');
  const nws=o.news.map(s=>`<div>${s}</div>`).join('');
  return `<div class="welcome"><span class="lbl">fin-agent v2.0.0</span>
    <div class="l"><b>${o.hello}</b>${robotSVG(o.cls||'')}<small>${o.meta}<br>${o.path}</small></div>
    <div class="r"><h4>Nedávná aktivita</h4><div>${act}<div class="dim">… /resume pro víc</div></div>
    <h4>${o.newsTitle||'Co je nového'}</h4><div>${nws}</div></div></div>`}
function agentRun(el,cfg){
  el.innerHTML=welcomeBox(cfg.box)+`<div class="tline"><span class="p">&gt;</span> <span class="typed"></span><span class="cursor"></span></div><div class="steps"></div>`;
  const typed=$('.typed',el),steps=$('.steps',el),cur=$('.cursor',el);
  let run=0;
  const play=()=>{const id=++run;typed.textContent='';steps.innerHTML='';cur.style.display='';
    let i=0;const txt=cfg.prompt;
    const type=()=>{if(id!==run)return;i=Math.min(txt.length,i+(reduce?txt.length:3));typed.textContent=txt.slice(0,i);if(i<txt.length)setTimeout(type,14);else{cur.style.display='none';setTimeout(()=>next(0),400)}};
    const next=k=>{if(id!==run||k>=cfg.steps.length){cfg.onDone&&id===run&&cfg.onDone();return}
      const s=cfg.steps[k];const d=document.createElement('div');d.className='step';
      d.innerHTML=`<div>${s.t}${s.bar?`<div class="pbar"><span class="tr"><i></i></span><em>${s.bar[0]}</em><span style="color:#8e8e92">${s.bar[1]}</span></div>`:''}${s.sub?`<span class="sub">└ ${s.sub}</span>`:''}</div>`;
      steps.appendChild(d);requestAnimationFrame(()=>{d.classList.add('on');const b=$('.tr i',d);if(b)setTimeout(()=>b.style.width='100%',60)});
      setTimeout(()=>{d.classList.add('done');next(k+1)},reduce?0:(s.bar?1200:700))};
    type()};
  onVisible(el,play,.35);
  return play;
}
function setupReveal(){const io=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}},{threshold:.12});$$('.reveal').forEach(n=>io.observe(n))}

/* label stacked table cells for narrow screens */
new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document.body,{childList:true,subtree:true});
