if(typeof document!=='undefined'){
const cv=document.getElementById('cv'),ctx=cv.getContext('2d'),out=document.getElementById('out'),dl=document.getElementById('dl');let blob=null;
async function run(){const f=document.getElementById('file').files[0];if(!f)return;const kb=+document.getElementById('preset').value;
try{
const img=new Image();const url=URL.createObjectURL(f);img.src=url;await img.decode();URL.revokeObjectURL(url);
if(!img.width||!img.height)throw new Error('bad image');
let scale=Math.min(1,1600/img.width);
for(let attempt=0;attempt<8;attempt++){cv.width=Math.max(1,Math.round(img.width*scale));cv.height=Math.max(1,Math.round(img.height*scale));
ctx.fillStyle='#fff';ctx.fillRect(0,0,cv.width,cv.height);ctx.drawImage(img,0,0,cv.width,cv.height);
let q=.9;blob=await new Promise(res=>{const step=()=>cv.toBlob(b=>{if(!b||b.size<=kb*1024||q<=.12)res(b);else{q-=.08;step()}},'image/jpeg',q);step()});
if(!blob)throw new Error('encode failed');
if(blob.size<=kb*1024)break;scale*=.7}
dl.disabled=false;const sizeKb=blob.size/1024;
out.textContent=sizeKb<=kb?`Ready: ${sizeKb.toFixed(1)} KB (target ${kb} KB), ${cv.width}×${cv.height}px.`
:`Closest possible: ${sizeKb.toFixed(1)} KB (target ${kb} KB), ${cv.width}×${cv.height}px — this image cannot shrink further without losing the picture.`;
}catch(e){blob=null;dl.disabled=true;out.textContent='That file could not be read as an image. Choose a JPG or PNG.'}}
document.getElementById('file').onchange=run;document.getElementById('preset').onchange=run;
dl.onclick=()=>{if(!blob)return;const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='pocket-tools-compressed.jpg';a.click()};
}
