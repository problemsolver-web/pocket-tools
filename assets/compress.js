const cv=document.getElementById('cv'),ctx=cv.getContext('2d'),out=document.getElementById('out'),dl=document.getElementById('dl');let blob=null;
async function run(){const f=document.getElementById('file').files[0];if(!f)return;const kb=+document.getElementById('preset').value;
const img=new Image();img.src=URL.createObjectURL(f);await img.decode();let scale=Math.min(1,1600/img.width);
for(let attempt=0;attempt<6;attempt++){cv.width=Math.round(img.width*scale);cv.height=Math.round(img.height*scale);
ctx.fillStyle='#fff';ctx.fillRect(0,0,cv.width,cv.height);ctx.drawImage(img,0,0,cv.width,cv.height);
let q=.9;blob=await new Promise(res=>{const step=()=>cv.toBlob(b=>{if(b.size<=kb*1024||q<=.12)res(b);else{q-=.08;step()}},'image/jpeg',q);step()});
if(blob.size<=kb*1024)break;scale*=.75}
dl.disabled=false;out.textContent=`Ready: ${(blob.size/1024).toFixed(1)} KB (target ${kb} KB), ${cv.width}×${cv.height}px.`}
document.getElementById('file').onchange=run;document.getElementById('preset').onchange=run;
dl.onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='pocket-tools-compressed.jpg';a.click()};
