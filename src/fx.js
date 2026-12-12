/* ================= vrstva efektů (web-z-inspirace) ================= */
const FINE=matchMedia('(pointer: fine)').matches;
const PAGE=document.body.dataset.page||'index';
const czk=(v,d=0)=>Number(v).toLocaleString('cs-CZ',{minimumFractionDigits:d,maximumFractionDigits:d});
document.body.insertAdjacentHTML('afterbegin','<div id="progress" aria-hidden="true"></div><div id="glow" aria-hidden="true"></div><canvas id="fx" aria-hidden="true"></canvas>');

/* canvas s DPR, kreslí jen když je vidět */
function loop(canvas,draw){const ctx=canvas.getContext('2d');let w=0,h=0,vis=false,raf=0;
  const fit=()=>{const d=Math.min(devicePixelRatio||1,2);w=canvas.clientWidth;h=canvas.clientHeight;canvas.width=w*d;canvas.height=h*d;ctx.setTransform(d,0,0,d,0,0);if(reduce||!vis)draw(ctx,w,h,0)};
  const frame=t=>{draw(ctx,w,h,t);if(vis&&!reduce)raf=requestAnimationFrame(frame)};
  new ResizeObserver(fit).observe(canvas);
  new IntersectionObserver(([e])=>{vis=e.isIntersecting;cancelAnimationFrame(raf);if(vis&&!reduce)raf=requestAnimationFrame(frame)}).observe(canvas);
  return{redraw:()=>draw(ctx,w,h,performance.now())}}

/* téma: animovaný přepínač den/noc */
(function theme(){const b=$('#tgl');if(!b)return;
  const cur=()=>document.documentElement.dataset.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
  const sync=()=>{const d=cur()==='dark';b.setAttribute('aria-pressed',d);b.setAttribute('aria-label',d?'Přepnout na světlý režim':'Přepnout na tmavý režim')};
  b.addEventListener('click',e=>{const t=cur()==='dark'?'light':'dark';document.documentElement.dataset.theme=t;try{localStorage.setItem('theme',t)}catch(_){}sync();burst(e.clientX,e.clientY,16,5,t==='dark'?['#2f5bff','#c8ff3d','#fff']:['#ffb020','#ffe58a','#ff5a5f'])});
  sync()})();

/* menu ☰ */
(function menu(){const b=$('.menu-btn'),nav=$('.topbar .nav');if(!b||!nav)return;
  b.addEventListener('click',()=>{const o=nav.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'✕':'☰'});
  addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open'))b.click()})})();

/* šipky ← → mezi stránkami (ne v polích) */
addEventListener('keydown',e=>{if(e.altKey||e.metaKey||e.ctrlKey||e.shiftKey||e.target.closest('input,textarea,select,[contenteditable],table'))return;
  const a=e.key==='ArrowRight'?$('[data-key=next]'):e.key==='ArrowLeft'?$('[data-key=prev]'):null;if(a)location.href=a.href});
const quietVT=vt=>vt&&[vt.ready,vt.finished,vt.updateCallbackDone].forEach(p=>p&&p.catch(()=>{}));
addEventListener('pageswap',e=>quietVT(e.viewTransition));addEventListener('pagereveal',e=>quietVT(e.viewTransition));

/* kawai: rozdělení na písmena (Blur In, Slot Drop, Springy) */
function splitText(el){if(el.dataset.split)return;el.dataset.split=1;el.setAttribute('aria-label',el.textContent.replace(/\s+/g,' ').trim());let i=0;
  const wrap=node=>[...node.childNodes].forEach(ch=>{if(ch.nodeType!==3)return wrap(ch);const f=document.createDocumentFragment();
    ch.textContent.split(/(\s+)/).forEach(p=>{if(!p)return;if(/^\s+$/.test(p)){f.append(' ');return}const w=document.createElement('span');w.className='w';w.setAttribute('aria-hidden','true');
      [...p].forEach(c=>{const s=document.createElement('span');s.className='c';s.style.setProperty('--i',i++);s.textContent=c;w.append(s)});f.append(w)});ch.replaceWith(f)});
  wrap(el)}
$$('.ptitle h1').forEach(h=>h.classList.add('split'));$$('.sec-h h2').forEach(h=>h.classList.add('slotin'));
$$('.split,.slotin,.springy').forEach(splitText);

/* kawai: Binary Decode / Shuffle */
function decode(el,glyphs='01'){const fin=el.dataset.final??(el.dataset.final=el.textContent);if(reduce)return;const t0=performance.now(),dur=1000;
  const tick=now=>{const p=Math.min(1,(now-t0)/dur),keep=Math.floor(p*fin.length);el.textContent=[...fin].map((c,k)=>k<keep||/[\s.,%°–·]/.test(c)?c:glyphs[Math.random()*glyphs.length|0]).join('');if(p<1)requestAnimationFrame(tick);else el.textContent=fin};requestAnimationFrame(tick)}

/* objevování při scrollu */
const fxIO=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const t=e.target;t.classList.add('go','in');
  if(t.matches('[data-decode]'))decode(t,t.dataset.decode||'01');
  if(t.matches('[data-count]'))countUp(t,+t.dataset.count,{dec:+(t.dataset.dec||0),pre:t.dataset.pre||'',suf:t.dataset.suf||'',dur:1400});
  fxIO.unobserve(t)}),{threshold:.2});
$$('.split:not([data-manual]),.slotin,[data-decode],[data-count]').forEach(n=>fxIO.observe(n));

/* progress čtení + parallax blobů + scroll háčky */
const onScroll=[];let ticking=false;const blobs=$$('.blob');
addEventListener('scroll',()=>{if(ticking)return;ticking=true;requestAnimationFrame(()=>{const max=document.documentElement.scrollHeight-innerHeight;
  $('#progress').style.transform=`scaleX(${max>0?scrollY/max:0})`;
  if(!reduce)blobs.forEach(b=>{const r=b.parentElement.getBoundingClientRect();b.style.transform=`translateY(${r.top*+b.dataset.speed}px)`});
  onScroll.forEach(f=>f());ticking=false})},{passive:true});

/* světlo za kurzorem, magnetická tlačítka, 3D tilt se spotlightem (delegovaně, funguje i na prvky vzniklé později) */
if(FINE&&!reduce){const glow=$('#glow');let magEl=null,tiltEl=null;
  addEventListener('pointermove',e=>{glow.style.transform=`translate(${e.clientX}px,${e.clientY}px)`;
    const m=e.target.closest&&e.target.closest('.mag');if(magEl&&magEl!==m){magEl.style.transform='';magEl=null}
    if(m){magEl=m;const r=m.getBoundingClientRect();m.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.28}px,${(e.clientY-r.top-r.height/2)*.38}px)`}
    const c=e.target.closest&&e.target.closest('.tilt');if(tiltEl&&tiltEl!==c){tiltEl.style.transform='';tiltEl=null}
    if(c){tiltEl=c;const r=c.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;c.style.setProperty('--x',x+'px');c.style.setProperty('--y',y+'px');
      c.style.transform=`perspective(900px) rotateX(${(y/r.height-.5)*-9}deg) rotateY(${(x/r.width-.5)*11}deg) translateY(-6px)`}},{passive:true});
  document.documentElement.addEventListener('pointerleave',()=>{glow.style.opacity=0});
}

/* částice: konfety, jiskry, ohňostroj */
const FXP=[];let fxRun=false;const FXC=['#00c27a','#c8ff3d','#2f5bff','#ffb020','#ff5a5f'];
function fxLoop(){const c=$('#fx'),ctx=c.getContext('2d');if(c.width!==innerWidth||c.height!==innerHeight){c.width=innerWidth;c.height=innerHeight}
  ctx.clearRect(0,0,c.width,c.height);
  for(let i=FXP.length-1;i>=0;i--){const p=FXP[i];p.vy+=p.g;p.vx*=p.drag;p.vy*=p.drag;p.x+=p.vx;p.y+=p.vy;p.life-=p.decay;p.r+=p.vr;
    if(p.life<=0||p.y>c.height+30){FXP.splice(i,1);continue}ctx.globalAlpha=Math.min(1,p.life);ctx.fillStyle=p.c;
    if(p.kind==='conf'){ctx.save();ctx.translate(p.x,p.y);ctx.rotate(p.r);ctx.fillRect(-p.s/2,-p.s/4,p.s,p.s/2);ctx.restore()}
    else if(p.kind==='coin'){ctx.font=`${p.s}px system-ui`;ctx.fillText(p.t,p.x,p.y)}
    else{ctx.beginPath();ctx.arc(p.x,p.y,p.s*p.life,0,7);ctx.fill()}}
  ctx.globalAlpha=1;if(FXP.length)requestAnimationFrame(fxLoop);else fxRun=false}
function emit(list){if(reduce)return;FXP.push(...list);if(FXP.length>900)FXP.splice(0,FXP.length-900);if(!fxRun){fxRun=true;requestAnimationFrame(fxLoop)}}
const part=o=>({vx:0,vy:0,g:0,drag:1,life:1,decay:.02,r:0,vr:0,s:3,kind:'dot',c:FXC[Math.random()*5|0],...o});
function confetti(x=innerWidth/2,y=innerHeight/2){emit(Array.from({length:150},(_,i)=>i%10===0
  ?part({x,y,kind:'coin',t:['💸','🪙','📈'][i%3],vx:(Math.random()-.5)*14,vy:-Math.random()*15-4,g:.45,drag:.99,decay:.008,s:20})
  :part({x,y,kind:'conf',vx:(Math.random()-.5)*16,vy:-Math.random()*16-4,g:.45,drag:.99,decay:.006,r:Math.random()*6.3,vr:(Math.random()-.5)*.4,s:6+Math.random()*6})))}
function burst(x,y,n=14,sp=5,cols=FXC){emit(Array.from({length:n},(_,i)=>{const a=i/n*6.283+Math.random()*.3,v=sp*(.6+Math.random()*.6);return part({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,drag:.92,decay:.035,s:2.6,c:cols[i%cols.length]})}))}
function fireworks(){for(let k=0;k<5;k++)setTimeout(()=>{const x=innerWidth*(.2+Math.random()*.6),y=innerHeight*(.15+Math.random()*.35),col=[FXC[k%5],'#fff'];
  emit(Array.from({length:70},(_,i)=>{const a=i/70*6.283,v=3+Math.random()*4;return part({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,g:.06,drag:.975,decay:.012,s:2.4,c:col[i%2]})}))},k*240)}
addEventListener('pointerdown',e=>{if(e.target.closest('input,textarea,select,table,svg,canvas'))return;burst(e.clientX,e.clientY,10,4)},{passive:true});
/* vlna po kliknutí na tlačítko */
document.addEventListener('pointerdown',e=>{const b=e.target.closest('.btn');if(!b||reduce)return;const r=b.getBoundingClientRect(),d=Math.max(r.width,r.height),s=document.createElement('span');
  s.className='rip';s.style.cssText=`width:${d}px;height:${d}px;left:${e.clientX-r.left-d/2}px;top:${e.clientY-r.top-d/2}px`;b.append(s);setTimeout(()=>s.remove(),700)});
$$('[data-confetti]').forEach(b=>b.addEventListener('click',e=>confetti(e.clientX,e.clientY)));

/* patička: wordmark se rozsvítí pod myší */
$$('.wordmark').forEach(w=>w.parentElement.addEventListener('pointermove',e=>{const r=w.getBoundingClientRect();w.style.setProperty('--x',e.clientX-r.left+'px');w.style.setProperty('--y',e.clientY-r.top+'px')}));

/* ================= wow prvek každé podstránky (pás pod titulkem) ================= */
(function wow(){const pt=$('.ptitle');if(!pt||PAGE==='index')return;
  const c=document.createElement('canvas');c.className='wow';c.setAttribute('aria-hidden','true');pt.append(c);
  const M={x:-1,y:-1,on:false};pt.parentElement.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect();M.x=e.clientX-r.left;M.y=e.clientY-r.top;M.on=M.y>0&&M.y<r.height});
  pt.parentElement.addEventListener('pointerleave',()=>M.on=false);
  const dark=()=>document.documentElement.dataset.theme==='dark'||(!document.documentElement.dataset.theme&&matchMedia('(prefers-color-scheme: dark)').matches);
  const hint=t=>{const h=document.createElement('span');h.className='hint';h.textContent=t;pt.append(h)};

  if(PAGE==='earnings'){ // originkit Predictive Arc + hlasová vlna: tón managementu
    hint('Přejeď myší po vlně: tvůj kurzor je mikrofon');
    loop(c,(ctx,w,h,t)=>{ctx.clearRect(0,0,w,h);const n=Math.floor(w/9),mid=h*.55;
      for(let i=0;i<n;i++){const x=i*9+4,k=i/n,near=M.on?Math.exp(-(((x-M.x)/120)**2)):0;
        const a=(.25+.75*Math.abs(Math.sin(k*17+t*.002)*Math.sin(k*5.3-t*.0013)))*(1-Math.abs(k-.5)*1.3)*h*.32*(1+near*1.2);
        ctx.fillStyle=near>.3?'rgba(200,255,61,.95)':`rgba(0,194,122,${.22+.3*(1-Math.abs(k-.5))})`;ctx.fillRect(x-2.5,mid-a,5,a*2)}
      ctx.beginPath();for(let i=0;i<=120;i++){const k=i/120,x=k*w,y=mid-h*.28*Math.sin(k*3.1+t*.0006)*Math.cos(k*1.7);i?ctx.lineTo(x,y):ctx.moveTo(x,y)}
      ctx.strokeStyle='rgba(47,91,255,.7)';ctx.lineWidth=3;ctx.setLineDash([2,8]);ctx.stroke();ctx.setLineDash([])});
  }
  if(PAGE==='portfolio'){ // originkit Particle Saturn: třídy aktiv krouží po orbitách
    hint('Myší nakloníš orbity portfolia');
    const A=[['akcie USA','#2f5bff',.52],['akcie svět','#00c27a',.1],['dluhopisy','#c8ff3d',.18],['zlato','#ffb020',.12],['hotovost','#ff5a5f',.08]];
    const P=Array.from({length:1100},(_,i)=>({k:i%5,a:Math.random()*6.283,r:.55+Math.random()*.5,s:.4+Math.random()}));let tx=.35,ty=0;
    loop(c,(ctx,w,h,t)=>{ctx.clearRect(0,0,w,h);const cx=w/2,cy=h/2,R=Math.min(w*.42,h*1.4);
      const tilt=M.on?.18+M.y/h*.4:.32,yaw=M.on?(M.x/w-.5)*.8:0;tx+=(tilt-tx)*.06;ty+=(yaw-ty)*.06;
      for(const p of P){if(!reduce)p.a+=.0016*p.s*(1+p.k*.25);const rr=R*p.r*(.55+p.k*.11),x=Math.cos(p.a+ty)*rr,z=Math.sin(p.a+ty)*rr;
        const y=z*tx,sz=(z>0?3.4:2.2);ctx.globalAlpha=z>0?.95:.35;ctx.fillStyle=A[p.k][1];ctx.fillRect(cx+x-sz/2,cy+y-sz/2,sz,sz)}
      ctx.globalAlpha=1;const g=ctx.createRadialGradient(cx-8,cy-8,4,cx,cy,34);g.addColorStop(0,'#fff');g.addColorStop(.4,'#c8ff3d');g.addColorStop(1,'rgba(0,194,122,0)');
      ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx,cy,34,0,7);ctx.fill();
      ctx.font='700 14px Satoshi,system-ui';ctx.textAlign='center';A.forEach((a,k)=>{const rr=R*(.55+k*.11)*1.05,ang=t*.00025+k*1.25,x=cx+Math.cos(ang+ty)*rr,y=cy+Math.sin(ang+ty)*rr*tx-10,tw=ctx.measureText(a[0]).width+22;
        ctx.fillStyle=dark()?'rgba(10,20,64,.85)':'rgba(255,255,255,.9)';ctx.beginPath();ctx.roundRect(x-tw/2,y-13,tw,24,12);ctx.fill();ctx.fillStyle=a[1];ctx.beginPath();ctx.arc(x-tw/2+10,y-1,4,0,7);ctx.fill();ctx.fillStyle=dark()?'#fff':'#0a1440';ctx.fillText(a[0],x+5,y+4)})});
  }
  if(PAGE==='fraud'){ // originkit Cursor Ring Field: lupa nad čísly odhalí podezřelé cifry
    hint('Posouvej lupu: červené cifry jsou podezřelé');
    const R=rng(7),cell=22;let auto=0;
    loop(c,(ctx,w,h,t)=>{ctx.clearRect(0,0,w,h);const cols=Math.ceil(w/cell),rows=Math.ceil(h/cell);
      const lx=M.on?M.x:w/2+Math.cos(t*.0006)*w*.3,ly=M.on?M.y:h/2+Math.sin(t*.0011)*h*.25,LR=95;
      ctx.font='600 14px JetBrains Mono,monospace';ctx.textAlign='center';ctx.textBaseline='middle';const rr=rng(11);
      for(let y=0;y<rows;y++)for(let x=0;x<cols;x++){const d=(Math.floor(rr()*10)+Math.floor(t/900+x*3+y*7))%10,bad=((x*31+y*17)%23)===0;
        const px=x*cell+cell/2,py=y*cell+cell/2,dist=Math.hypot(px-lx,py-ly),k=Math.max(0,1-dist/LR);
        ctx.fillStyle=k>0&&bad?`rgba(255,59,79,${.35+k*.65})`:dark()?`rgba(154,166,214,${.12+k*.7})`:`rgba(10,20,64,${.1+k*.65})`;
        ctx.fillText(bad&&k>0?'!':d,px,py)}
      for(let i=0;i<3;i++){const ph=reduce?i/3:(t/1300+i/3)%1;ctx.strokeStyle=`rgba(0,194,122,${(1-ph)*.7})`;ctx.lineWidth=2;ctx.beginPath();ctx.arc(lx,ly,LR*.6+ph*40,0,7);ctx.stroke()}
      ctx.strokeStyle='rgba(200,255,61,.9)';ctx.lineWidth=3;ctx.beginPath();ctx.arc(lx,ly,LR*.6,0,7);ctx.stroke();
      ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(lx+LR*.43,ly+LR*.43);ctx.lineTo(lx+LR*.75,ly+LR*.75);ctx.stroke()});
  }
  if(PAGE==='traders')setTimeout(()=>{ // 21st chart-lines: výnos kopie všech traderů ze žebříčku přes sebe (skutečná data)
    let L;try{L=TR.t.map(t=>({n:t.n,g:growth(t.m).map(p=>p[1])}))}catch(_){return}
    hint('Každá čára = kopie jednoho tradera za 30 dní · najeď myší');
    const lo=Math.min(...L.flatMap(l=>l.g)),hi=Math.max(...L.flatMap(l=>l.g));
    loop(c,(ctx,w,h,t)=>{ctx.clearRect(0,0,w,h);const pad=14,X=(i,n)=>pad+i/(n-1)*(w-pad*2-120),Y=v=>h-pad-(v-lo)/(hi-lo||1)*(h-pad*2),grow=reduce?1:Math.min(1,t/1500);
      let hov=-1;if(M.on){let best=1e9;L.forEach((l,k)=>{const i=Math.round(Math.min(1,Math.max(0,(M.x-pad)/(w-pad*2-120)))*(l.g.length-1)),d=Math.abs(Y(l.g[i])-M.y);if(d<best){best=d;hov=k}})}
      ctx.strokeStyle=dark()?'rgba(255,255,255,.25)':'rgba(10,20,64,.25)';ctx.setLineDash([4,6]);ctx.beginPath();ctx.moveTo(pad,Y(1));ctx.lineTo(w-pad-120,Y(1));ctx.stroke();ctx.setLineDash([]);
      L.forEach((l,k)=>{const n=Math.max(2,Math.ceil(l.g.length*grow)),up=l.g.at(-1)>=1,on=k===hov;ctx.globalAlpha=hov<0?.75:on?1:.15;ctx.lineWidth=on?3.5:1.8;ctx.strokeStyle=up?'#00c27a':'#ff5a5f';
        ctx.beginPath();for(let i=0;i<n;i++){const x=X(i,l.g.length),y=Y(l.g[i]);i?ctx.lineTo(x,y):ctx.moveTo(x,y)}ctx.stroke()});
      ctx.globalAlpha=1;ctx.font='600 12px Satoshi,system-ui';ctx.textBaseline='middle';ctx.textAlign='left';
      if(hov>=0&&grow===1){const l=L[hov],v=l.g.at(-1);ctx.fillStyle=dark()?'#fff':'#0a1440';ctx.font='700 14px Satoshi,system-ui';ctx.fillText(`${l.n}  ${sgn((v-1)*100,1,' %')}`,w-pad-114,Y(v))}
      else{ctx.fillStyle='#00a368';ctx.fillText(`${L.filter(l=>l.g.at(-1)>=1).length}× zisk`,w-pad-114,Y(hi)+6);ctx.fillStyle='#e0314a';ctx.fillText(`${L.filter(l=>l.g.at(-1)<1).length}× ztráta`,w-pad-114,Y(lo)-6)}});
  },0);
  if(PAGE==='copy')setTimeout(()=>{ // originkit Data Pixel Arc: skutečný počet obchodů každého politika
    let pols;try{pols=[...DATA.pols].sort((a,b)=>b.t.length-a.t.length)}catch(_){return}
    const max=pols[0].t.length;
    hint('Pixelové pruhy = počet zveřejněných obchodů od 6/2025 · u Khanny je to strop API · najeď myší');
    const cols=['#00c27a','#2f5bff','#ffb020','#ff5a5f','#7b5cff'];
    loop(c,(ctx,w,h,t)=>{ctx.clearRect(0,0,w,h);const L=150,Rt=90,top=14,row=(h-top*2)/pols.length,px=6,gap=2,cells=Math.floor((w-L-Rt)/(px+gap));
      const grow=reduce?1:Math.min(1,t/1400);const hov=M.on?Math.floor((M.y-top)/row):-1;ctx.textBaseline='middle';
      pols.forEach((p,i)=>{const y=top+i*row+row/2,on=i===hov,n=Math.max(1,Math.round(p.t.length/max*cells*grow));ctx.globalAlpha=hov<0||on?1:.3;
        ctx.font=`${on?700:600} 13px Satoshi,system-ui`;ctx.textAlign='right';ctx.fillStyle=dark()?'#cfd7ff':'#0a1440';ctx.fillText(p.n,L-12,y);
        ctx.fillStyle=cols[i%5];for(let k=0;k<n;k++)ctx.fillRect(L+k*(px+gap),y-px/2-(on?1:0),px,px+(on?2:0));
        ctx.textAlign='left';ctx.font='600 13px JetBrains Mono,monospace';ctx.fillStyle=dark()?'#fff':'#0a1440';ctx.fillText(czk(Math.round(p.t.length*grow)),L+n*(px+gap)+8,y)});
      ctx.globalAlpha=1});
  },0);
})();
