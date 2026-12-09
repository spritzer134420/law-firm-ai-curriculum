{
const $=s=>document.querySelector(s);
const $$=s=>Array.from(document.querySelectorAll(s));
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const LID=document.body.dataset.lesson||'x';
const K='lfai-'+LID+'-';
const S={get(k,d){try{const v=localStorage.getItem(K+k);return v==null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem(K+k,JSON.stringify(v))}catch(e){}}};

/* label stacked table cells for phones */
$$('table.stack').forEach(t=>{const h=Array.from(t.querySelectorAll('thead th')).map(th=>th.textContent);t.querySelectorAll('tbody tr').forEach(r=>Array.from(r.cells).forEach((c,i)=>{c.dataset.l=i===0?'':(h[i]||'');}));});

/* copy */
function flash(btn,msg){const old=btn.dataset.old||btn.textContent;btn.dataset.old=old;btn.textContent=msg;clearTimeout(btn._t);btn._t=setTimeout(()=>{btn.textContent=old;},1800);}
async function copyText(t,btn){
  try{await navigator.clipboard.writeText(t);flash(btn,'Copied');}
  catch(e){
    try{const ta=document.createElement('textarea');ta.value=t;ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();const ok=document.execCommand('copy');ta.remove();flash(btn,ok?'Copied':'Copy blocked here');}
    catch(e2){flash(btn,'Copy blocked here');}
  }
}
const scriptText=()=>$$('#script h3, #script p').map(el=>el.tagName==='H3'?el.textContent.toUpperCase():el.textContent).join('\n\n');
document.addEventListener('click',e=>{
  const b=e.target.closest('[data-copy]');
  if(b){const t=b.dataset.copy.split(',').map(id=>{const el=document.getElementById(id);return el?el.textContent.trim():'';}).join('\n\n');copyText(t,b);return;}
  const s=e.target.closest('[data-copyscript]');
  if(s){copyText(document.title+' (podcast script)\n\n'+scriptText(),s);}
});

/* read aloud */
const paras=$$('#script p');
const listen=$('#listen'),stopb=$('#stop');
const synth=('speechSynthesis' in window)?window.speechSynthesis:null;
let stopped=true,paused=false,voice=null;
function pickVoice(){
  if(!synth)return;
  const vs=synth.getVoices().filter(v=>/^en/i.test(v.lang));
  const pref=[/natural/i,/premium/i,/enhanced/i,/Google US English/i,/Samantha/i,/Aria/i,/Jenny/i];
  voice=null;for(const r of pref){voice=vs.find(v=>r.test(v.name));if(voice)break;}
  if(!voice)voice=vs.find(v=>/en(-|_)US/i.test(v.lang))||vs[0]||null;
}
function mark(i){paras.forEach((p,j)=>p.classList.toggle('reading',j===i));}
function endRead(){stopped=true;paused=false;mark(-1);if(listen)listen.textContent='Listen with device voice';if(stopb)stopb.hidden=true;}
function speak(i){
  if(stopped||i>=paras.length){endRead();return;}
  mark(i);
  const u=new SpeechSynthesisUtterance(paras[i].textContent);
  if(voice)u.voice=voice;u.rate=1;
  u.onend=()=>{if(!stopped&&!paused)speak(i+1);};
  synth.speak(u);
}
const ep=document.querySelector('#script audio');
function bindEp(){
  const vn=document.getElementById('voicenote');if(vn)vn.textContent='Plays the NotebookLM episode. Use the player for speed and skipping.';
  const lbl=()=>{listen.textContent=ep.paused?(ep.currentTime>0&&!ep.ended?'Resume episode':'Play episode'):'Pause episode';stopb.hidden=ep.paused&&ep.currentTime===0;};
  listen.textContent='Play episode';
  listen.addEventListener('click',()=>{try{if(ep.paused){const r=ep.play();if(r&&r.catch)r.catch(()=>{});}else ep.pause();}catch(e){}});
  stopb.addEventListener('click',()=>{ep.pause();ep.currentTime=0;lbl();});
  ['play','pause','ended','seeked'].forEach(ev=>ep.addEventListener(ev,lbl));
}
if(listen&&ep){bindEp();}
else if(listen){
  if(!synth){listen.hidden=true;const vn=$('#voicenote');if(vn)vn.textContent='This browser has no built-in voice. Paste the script into NotebookLM as a source to generate audio.';}
  else{
    pickVoice();try{synth.onvoiceschanged=pickVoice;}catch(e){}
    listen.addEventListener('click',()=>{
      try{
        if(stopped){synth.cancel();stopped=false;paused=false;listen.textContent='Pause';stopb.hidden=false;speak(0);}
        else if(!paused){synth.pause();paused=true;listen.textContent='Resume';}
        else{synth.resume();paused=false;listen.textContent='Pause';}
      }catch(e){endRead();}
    });
    stopb.addEventListener('click',()=>{stopped=true;try{synth.cancel();}catch(e){}endRead();});
  }
}

/* quiz */
const qd=$('#quizdata');
const Q=qd?JSON.parse(qd.textContent):[];
let ans=S.get('quiz',{});
function drawQuiz(){
  const list=$('#quizlist');if(!list)return;
  list.innerHTML=Q.map((x,i)=>{
    const got=ans[i];const done=got!==undefined;
    const opts=x.o.map((t,j)=>{let c='opt';if(done){if(j===x.a)c+=' right';else if(j===got)c+=' wrong';}return `<button type="button" class="${c}" data-q="${i}" data-o="${j}"${done?' disabled':''}><span class="k">${'ABCDE'[j]}</span><span>${esc(t)}</span></button>`;}).join('');
    const fb=done?`<p class="fb">${got===x.a?'<b class="ok">Right.</b>':'<b class="bad">Not quite.</b>'} ${esc(x.e)}</p>`:'';
    return `<div class="q"><h4><b>${i+1}.</b>${esc(x.q)}</h4><div class="opts">${opts}</div>${fb}</div>`;
  }).join('');
  const n=Object.keys(ans).length;const sc=Object.entries(ans).filter(([i,v])=>Q[i]&&Q[i].a===v).length;
  $('#score').innerHTML=`${sc}<span> / ${Q.length}</span>`;
  $('#qcount').textContent=`${n} of ${Q.length} answered`;
  $('#qbar').style.width=(Q.length?n/Q.length*100:0)+'%';
}
if($('#quizlist')){
  $('#quizlist').addEventListener('click',e=>{const b=e.target.closest('.opt');if(!b||b.disabled)return;ans[b.dataset.q]=+b.dataset.o;S.set('quiz',ans);drawQuiz();});
  $('#qreset').addEventListener('click',()=>{ans={};S.set('quiz',ans);drawQuiz();});
  drawQuiz();
}

/* lab notes */
const notes=$$('textarea[data-label]');
const saved=S.get('notes',{});
notes.forEach(t=>{if(saved[t.id])t.value=saved[t.id];t.addEventListener('input',()=>{saved[t.id]=t.value;S.set('notes',saved);});});
const cn=$('#copynotes');
if(cn)cn.addEventListener('click',e=>{
  const body=notes.map(t=>`${t.dataset.label}\n${t.value.trim()||'(no notes)'}`).join('\n\n');
  copyText(document.title+': lab notes\n\n'+body,e.currentTarget);
});

/* progress */
const doneState=S.get('done',{});
const names={};$$('[data-done]').forEach(b=>{names[b.dataset.done]=b.dataset.name||b.dataset.done;});
function drawDone(){
  $$('[data-done]').forEach(b=>{const on=!!doneState[b.dataset.done];b.setAttribute('aria-pressed',on);b.textContent=(on?'Done: ':'Mark ')+names[b.dataset.done]+(on?'':' done');});
  $$('.secnav a[data-sec]').forEach(a=>a.classList.toggle('on',!!doneState[a.dataset.sec]));
  const n=['podcast','guide','quiz','lab'].filter(k=>doneState[k]).length;
  const p=$('#prog');if(p)p.textContent=n===4?'Lesson complete':`${n} of 4 done`;
}
$$('[data-done]').forEach(b=>b.addEventListener('click',()=>{doneState[b.dataset.done]=!doneState[b.dataset.done];S.set('done',doneState);drawDone();}));
drawDone();

/* course home progress */
$$('[data-lprog]').forEach(el=>{
  let d={};try{d=JSON.parse(localStorage.getItem('lfai-'+el.dataset.lprog+'-done')||'{}')||{};}catch(e){}
  const n=['podcast','guide','quiz','lab'].filter(k=>d[k]).length;
  el.style.setProperty('--p',(n/4*100)+'%');
  const lab=el.querySelector('.pl');if(lab)lab.textContent=n===4?'Complete':n?`${n} of 4`:'Not started';
  if(n===4)el.classList.add('full');
});
const tot=$('#totalprog');
if(tot){
  const all=$$('[data-lprog]');let c=0;all.forEach(el=>{if(el.classList.contains('full'))c++;});
  tot.textContent=`${c} of ${all.length} sessions complete`;
}
}
