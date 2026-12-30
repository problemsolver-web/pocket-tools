function exactAge(dob,on){let y=on.getFullYear()-dob.getFullYear(),m=on.getMonth()-dob.getMonth(),d=on.getDate()-dob.getDate();
if(d<0){m--;d+=new Date(on.getFullYear(),on.getMonth(),0).getDate()}if(m<0){y--;m+=12}return{y,m,d}}
function parseLocal(v){const p=String(v||'').split('-').map(Number);if(p.length!==3||p.some(isNaN))return null;
const d=new Date(p[0],p[1]-1,p[2]);return d.getFullYear()===p[0]&&d.getMonth()===p[1]-1&&d.getDate()===p[2]?d:null}
if(typeof document!=='undefined'){
const t=new Date();document.getElementById('on').value=[t.getFullYear(),String(t.getMonth()+1).padStart(2,'0'),String(t.getDate()).padStart(2,'0')].join('-');
document.getElementById('calc').onclick=()=>{const dob=parseLocal(document.getElementById('dob').value),on=parseLocal(document.getElementById('on').value);
const out=document.getElementById('out');if(!dob||!on){out.textContent='Enter both dates.';return}
if(dob>on){out.textContent='Date of birth is after the “age on” date — check both dates.';return}
const a=exactAge(dob,on);const bcs=a.y>=21&&a.y<=32,govt=a.y>=18&&a.y<=32;
out.textContent=`Age: ${a.y} years, ${a.m} months, ${a.d} days. BCS (21–32): ${bcs?'within range ✓':'outside range'}. Govt job (18–32): ${govt?'within range ✓':'outside range'}. Circular is final.`};
}
if(typeof module!=='undefined')module.exports={exactAge,parseLocal};
