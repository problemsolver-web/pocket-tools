const cv=document.getElementById('cv'),ctx=cv.getContext('2d'),out=document.getElementById('out'),dl=document.getElementById('dl');let blob=null;
function fit(w,h,kb){return new Promise(res=>{let q=.92;const step=()=>cv.toBlob(b=>{if(b.size<=kb*1024||q<=.15){res(b)}else{q-=.07;step()}},'image/jpeg',q);step()})}
async function run(){const f=document.getElementById('file').files[0];if(!f)return;const[w,h,kb0]=document.getElementById('preset').value.split(',').map(Number);
document.getElementById('kb').value=kb0;const kb=+document.getElementById('kb').value||kb0;const img=new Image();img.src=URL.createObjectURL(f);await img.decode();
cv.width=w;cv.height=h;const s=Math.max(w/img.width,h/img.height),sw=w/s,sh=h/s;ctx.fillStyle='#fff';ctx.fillRect(0,0,w,h);
ctx.drawImage(img,(img.width-sw)/2,(img.height-sh)/2,sw,sh,0,0,w,h);blob=await fit(w,h,kb);dl.disabled=false;
out.textContent=`Ready: ${w}×${h}px, ${(blob.size/1024).toFixed(1)} KB (limit ${kb} KB). Download and upload to your form.`}
document.getElementById('file').onchange=run;document.getElementById('preset').onchange=run;document.getElementById('kb').onchange=run;
dl.onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='pocket-tools-photo.jpg';a.click()};
