function exactAge(dob,on){let y=on.getFullYear()-dob.getFullYear(),m=on.getMonth()-dob.getMonth(),d=on.getDate()-dob.getDate();
if(d<0){m--;d+=new Date(on.getFullYear(),on.getMonth(),0).getDate()}if(m<0){y--;m+=12}return{y,m,d}}
if(typeof document!=='undefined'){
document.getElementById('on').value=new Date().toISOString().slice(0,10);
document.getElementById('calc').onclick=()=>{const dob=new Date(document.getElementById('dob').value),on=new Date(document.getElementById('on').value);
const out=document.getElementById('out');if(isNaN(dob)||isNaN(on)){out.textContent='Enter both dates.';return}
const a=exactAge(dob,on);const bcs=a.y>=21&&a.y<=32,govt=a.y>=18&&a.y<=32;
out.textContent=`Age: ${a.y} years, ${a.m} months, ${a.d} days. BCS (21–32): ${bcs?'within range ✓':'outside range'}. Govt job (18–32): ${govt?'within range ✓':'outside range'}. Circular is final.`};
}
if(typeof module!=='undefined')module.exports={exactAge};
