const RATES=[["Rocket DBBL ATM/branch",9.00],["Nagad app (Regular)",12.99],["bKash Priyo Agent*",13.95],["bKash ATM",14.90],["Nagad *167# / Islamic",15.00],["Rocket agent",16.70],["bKash other agent",18.50]];
function charges(amt){amt=+amt;if(!isFinite(amt)||amt<=0)return[];
// Priyo rate only applies within the ৳50,000/month limit — above that it must not win "cheapest".
return RATES.filter(([n])=>amt<=50000||!n.includes('Priyo')).map(([n,r])=>[n,r,amt*r/1000]).sort((a,b)=>a[2]-b[2])}
if(typeof document!=='undefined'){
function run(){const amt=+document.getElementById('amt').value;const rows=charges(amt);const out=document.getElementById('out');
if(!rows.length){out.textContent='Enter an amount above ৳0 to compare cash-out charges.';return}
out.innerHTML=`<strong>Cheapest: ${rows[0][0]} — ৳${rows[0][2].toFixed(2)}</strong> (need ৳${(amt+rows[0][2]).toFixed(2)} in balance)<br>`+
rows.map(([n,r,c])=>`${n}: ৳${c.toFixed(2)}`).join('<br>')+
(amt>50000?'<br><span class="small">bKash Priyo Agent rate hidden: it only applies within ৳50,000/month.</span>':'<br><span class="small">*Priyo rate only within ৳50,000/month limit.</span>')}
document.getElementById('calc').onclick=run;document.getElementById('amt').oninput=run;run();
}
if(typeof module!=='undefined')module.exports={charges,RATES};
