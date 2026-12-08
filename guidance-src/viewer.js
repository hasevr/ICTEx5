{
document.documentElement.classList.add('js');
if(location.search.includes('video'))document.documentElement.classList.add('video');
const st=document.getElementById('stage'),ss=[...st.querySelectorAll('section')],nt=document.getElementById('notes');
let k=Math.max(0,Math.min(ss.length-1,(parseInt(location.hash.slice(1))||1)-1));
function show(){ss.forEach((x,i)=>x.classList.toggle('on',i===k));const a=ss[k].querySelector('aside');nt.textContent=a?a.textContent:'';history.replaceState(null,'','#'+(k+1))}
addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key===' '||e.key==='PageDown')k=Math.min(ss.length-1,k+1);else if(e.key==='ArrowLeft'||e.key==='PageUp')k=Math.max(0,k-1);else if(e.key==='n'||e.key==='N')nt.style.display=nt.style.display==='block'?'none':'block';else if(e.key==='f'||e.key==='F')document.documentElement.requestFullscreen?.();else return;show()});
addEventListener('click',e=>{if(e.target.closest('#notes'))return;k=e.clientX>innerWidth/2?Math.min(ss.length-1,k+1):Math.max(0,k-1);show()});
show();
// ?check: list every element that sticks out of its slide (used by check.py)
if(location.search.includes('check')){document.documentElement.classList.add('check');
 addEventListener('load',()=>document.fonts.ready.then(()=>{const out=[];ss.forEach((s,i)=>{const r=s.getBoundingClientRect();
  s.querySelectorAll('*').forEach(el=>{if(el.closest('aside'))return;const b=el.getBoundingClientRect();if(!b.width&&!b.height)return;
   const d=Math.max(r.left-b.left,b.right-r.right,r.top-b.top,b.bottom-r.bottom);
   const over=el.scrollWidth>el.clientWidth+1&&getComputedStyle(el).overflow!=='visible';
   if(d>1||over)out.push(`${i+1} ${s.id}: <${el.tagName.toLowerCase()} class="${el.className}"> ${d>1?'sticks out '+Math.round(d/r.width*1920)+'px':'clipped'}: ${(el.textContent||'').trim().slice(0,40)}`)})});
  const p=document.createElement('pre');p.id='checkresult';p.textContent=out.length?out.join('\n'):'OK';document.body.append(p)}))}
}
