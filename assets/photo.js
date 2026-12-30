if(typeof document!=='undefined'){
const cv=document.getElementById('cv'),ctx=cv.getContext('2d'),out=document.getElementById('out'),dl=document.getElementById('dl');let blob=null;
function fit(kb){return new Promise(res=>{let q=.92;const step=()=>cv.toBlob(b=>{if(!b||b.size<=kb*1024||q<=.15){res(b)}else{q-=.07;step()}},'image/jpeg',q);step()})}
async function run(resetKb){const f=document.getElementById('file').files[0];if(!f)return;
const[w,h,kb0]=document.getElementById('preset').value.split(',').map(Number);
if(resetKb)document.getElementById('kb').value=kb0;
const kb=Math.min(2000,Math.max(5,+document.getElementById('kb').value||kb0));
try{
const img=new Image();const url=URL.createObjectURL(f);img.src=url;await img.decode();URL.revokeObjectURL(url);
if(!img.width||!img.height)throw new Error('bad image');
cv.width=w;cv.height=h;const s=Math.max(w/img.width,h/img.height),sw=w/s,sh=h/s;ctx.fillStyle='#fff';ctx.fillRect(0,0,w,h);
ctx.drawImage(img,(img.width-sw)/2,(img.height-sh)/2,sw,sh,0,0,w,h);blob=await fit(kb);
if(!blob)throw new Error('encode failed');
dl.disabled=false;
const sizeKb=blob.size/1024;
out.textContent=sizeKb<=kb?`Ready: ${w}×${h}px, ${sizeKb.toFixed(1)} KB (limit ${kb} KB). Download and upload to your form.`
:`Closest possible: ${w}×${h}px, ${sizeKb.toFixed(1)} KB — still above your ${kb} KB limit at lowest quality. Try a simpler photo or a higher limit.`;
}catch(e){blob=null;dl.disabled=true;out.textContent='That file could not be read as an image. Choose a JPG or PNG photo.'}}
document.getElementById('file').onchange=()=>run(false);
document.getElementById('preset').onchange=()=>run(true);
document.getElementById('kb').onchange=()=>run(false);
dl.onclick=()=>{if(!blob)return;const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='pocket-tools-photo.jpg';a.click()};
}
