const RATES=[["Rocket DBBL ATM/branch",9.00],["Nagad app (Regular)",12.99],["bKash Priyo Agent*",13.95],["bKash ATM",14.90],["Nagad *167# / Islamic",15.00],["Rocket agent",16.70],["bKash other agent",18.50]];
function charges(amt){return RATES.map(([n,r])=>[n,r,amt*r/1000]).sort((a,b)=>a[2]-b[2])}
function run(){const amt=+document.getElementById('amt').value||0;const rows=charges(amt);
if(typeof document!=='undefined'){
document.getElementById('out').innerHTML=`<strong>Cheapest: ${rows[0][0]} — ৳${rows[0][2].toFixed(2)}</strong> (need ৳${(amt+rows[0][2]).toFixed(2)} in balance)<br>`+
rows.map(([n,r,c])=>`${n}: ৳${c.toFixed(2)}`).join('<br>')+'<br><span class="small">*Priyo rate only within ৳50,000/month limit.</span>'}
document.getElementById('calc').onclick=run;document.getElementById('amt').oninput=run;run();
}
if(typeof module!=='undefined')module.exports={charges,RATES};
