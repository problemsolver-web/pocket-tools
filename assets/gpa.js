function calcGPA(points,fourth){const pts=(points||[]).map(p=>Math.min(5,Math.max(0,+p||0)));const n=pts.length;if(!n)return 0;if(pts.includes(0))return 0;const f=Math.min(5,Math.max(0,+fourth||0));const bonus=f>2?f-2:0;return Math.min(5,(pts.reduce((a,b)=>a+b,0)+bonus)/n)}
if(typeof document!=='undefined'){
let last=null;
function run(){const n=+document.getElementById('exam').value;const gs=[...document.querySelectorAll('.g')];
gs.forEach((g,i)=>g.closest('.subj').style.display=i<n?'':'none');const pts=gs.slice(0,n).map(g=>+g.value);
const f=+document.getElementById('fourth').value;const gpa=calcGPA(pts,f<0?0:f);last={n,gpa};
document.getElementById('out').textContent=pts.includes(0)?'Result: F — a compulsory subject is failed, so there is no GPA.':`Your GPA: ${gpa.toFixed(2)} / 5.00${gpa===5?' — GPA 5.00! 🎉':''}`}
document.getElementById('exam').onchange=run;document.getElementById('calc').onclick=run;
document.getElementById('share').onclick=async()=>{run();const c=document.createElement('canvas');c.width=1080;c.height=1080;const x=c.getContext('2d');
x.fillStyle='#0650FE';x.fillRect(0,0,1080,1080);x.fillStyle='#FFC531';x.font='bold 54px sans-serif';x.fillText('Pocket Tools',70,130);
x.fillStyle='#fff';x.font='bold 92px sans-serif';x.fillText('My GPA',70,420);x.font='bold 240px sans-serif';x.fillText(last.gpa.toFixed(2),70,680);
x.font='44px sans-serif';x.fillText('SSC/HSC GPA Calculator · Pocket Society',70,980);
c.toBlob(async b=>{const file=new File([b],'my-gpa.png',{type:'image/png'});
try{if(navigator.canShare&&navigator.canShare({files:[file]}))await navigator.share({files:[file],title:'My GPA'});else throw 0}catch(e){if(e&&e.name==='AbortError')return;
const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='my-gpa.png';a.click()}})};
run();
}
if(typeof module!=='undefined')module.exports={calcGPA};
