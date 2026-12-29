#!/usr/bin/env python3
"""Pocket Tools static generator. One template, genuinely different tool pages."""
import html, json, os, pathlib
ROOT=pathlib.Path(__file__).parent
BASE="https://problemsolver-web.github.io/pocket-tools"
CSS="""*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Noto Sans Bengali',sans-serif;color:#101828;background:#fff;line-height:1.65}
a{color:#0650FE}header.site{background:#050A14;color:#fff;padding:18px 20px}header.site .wrap{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}
.logo{font-weight:800;font-size:1.25rem;color:#fff;text-decoration:none}.logo span{color:#FFC531}
nav a{color:#fff;margin-left:16px;text-decoration:none;font-size:.95rem}main{max-width:920px;margin:auto;padding:28px 20px 70px}
.hero{background:#0650FE;color:#fff;border-radius:20px;padding:36px 28px;margin:10px 0 28px}.hero h1{margin:0 0 10px;font-size:2.2rem;line-height:1.15}
.badge{display:inline-block;background:#FFC531;color:#101828;border-radius:999px;padding:3px 12px;font-weight:700;font-size:.85rem}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}.card{border:2px solid #e5e7eb;border-radius:16px;padding:20px}
.card h2,.card h3{margin-top:0}.btn{display:inline-block;background:#0650FE;color:#fff;border:0;border-radius:999px;padding:12px 22px;font-size:1rem;cursor:pointer;text-decoration:none;font-weight:600}
.btn.coral{background:#FF6B4A}input,select{font-size:1rem;padding:11px;border:1.5px solid #cbd5e1;border-radius:10px;width:100%;margin:6px 0 14px}
label{font-weight:600}.result{background:#fff7e6;border:2px solid #FFC531;border-radius:14px;padding:18px;font-size:1.08rem;min-height:64px}
table{border-collapse:collapse;width:100%;margin:16px 0}th,td{border:1px solid #e5e7eb;padding:9px 11px;text-align:left}th{background:#050A14;color:#fff}
.small{color:#475467;font-size:.92rem}.warn{background:#fff1f0;border-left:5px solid #FF6B4A;padding:14px 18px;border-radius:8px}
footer{background:#050A14;color:#fff;padding:28px 20px}footer a{color:#FFC531}.wrap{max-width:920px;margin:auto}
canvas{max-width:100%;border:1px solid #e5e7eb;border-radius:10px;background:#fff}.row{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:640px){.row{grid-template-columns:1fr}.hero h1{font-size:1.7rem}}
"""
TOOLS=[
 ("photo-signature-resizer","Teletalk Photo & Signature Resizer (300×300 / 300×80)","Resize photo and signature for Teletalk, BCS, NTRCA and govt job forms in Bangladesh. Free, no upload — image never leaves your phone."),
 ("gpa-calculator","SSC & HSC GPA Calculator Bangladesh (4th Subject)","Calculate SSC/HSC GPA out of 5.00 with the 4th subject bonus rule. Free Bangla/English, shareable result card."),
 ("bkash-nagad-cashout-calculator","bKash, Nagad, Rocket Cash Out Charge Calculator","Compare cash out charges per 1,000 taka and find the cheapest way. Rates checked 30 Dec 2026."),
 ("age-calculator","Govt Job Age Calculator Bangladesh (BCS 21–32)","Check your age on any circular date and eligibility for BCS and govt jobs in Bangladesh."),
 ("compress-image-to-kb","Compress Image to 20KB / 50KB / 100KB","Compress JPG/PNG to an exact KB size for exam and job form uploads. 100% private, in-browser."),
]
def page(path,title,desc,body,lang="en",alt=None,schema=None):
    canon=f"{BASE}/{path}"
    alt_html=""
    if alt:
        alt_html=f'<link rel="alternate" hreflang="{alt[0]}" href="{BASE}/{alt[1]}"><link rel="alternate" hreflang="{lang}" href="{canon}"><link rel="alternate" hreflang="x-default" href="{BASE}/{path if lang=="en" else alt[1]}">'
    sch=""
    if schema:
        sch=f'<script type="application/ld+json">{json.dumps(schema)}</script>'
    home="../"*path.count("/") if path else "./"
    if lang=="bn": home="../"*(path.count("/"))
    doc=f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | Pocket Tools</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">{alt_html}
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary"><link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='20' fill='%230650FE'/><text x='50' y='68' font-size='58' text-anchor='middle' fill='%23FFC531' font-family='sans-serif' font-weight='bold'>P</text></svg>">
<style>{CSS}</style>{sch}</head><body>
<header class="site"><div class="wrap"><a class="logo" href="{home}">Pocket<span>Tools</span></a><nav><a href="{home}">All tools</a><a href="https://problemsolver-web.github.io/pocket-scam-shield/">Scam Shield</a><a href="{home}about.html">About</a></nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><strong>Pocket Society</strong> — free useful tools for Bangladesh and the world. No account, no upload, no tracking of what you type.<br>
<a href="{home}privacy.html">Privacy</a> · <a href="{home}terms.html">Terms</a> · <a href="{home}about.html">About</a></div></footer>
</body></html>"""
    p=ROOT/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(doc)
def webapp(name,desc,url):
    return {"@context":"https://schema.org","@type":"WebApplication","name":name,"description":desc,"url":url,"applicationCategory":"UtilitiesApplication","operatingSystem":"Any","browserRequirements":"Requires JavaScript","offers":{"@type":"Offer","price":"0","priceCurrency":"BDT"},"publisher":{"@type":"Organization","name":"Pocket Society"}}
def related(current,prefix=""):
    items="".join(f'<div class="card"><h3><a href="{prefix}{s}.html">{t}</a></h3><p class="small">{d}</p></div>' for s,t,d in TOOLS if s!=current)
    return f'<h2>More free tools</h2><div class="grid">{items}</div>'
def faq(qs):
    return "<h2>Frequently asked questions</h2>"+"".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in qs)

# HOME
cards="".join(f'<div class="card"><h2><a href="tools/{s}.html">{t}</a></h2><p>{d}</p><a class="btn" href="tools/{s}.html">Use free tool</a></div>' for s,t,d in TOOLS)
page("index.html","Free Useful Tools for Bangladesh — Photo Resizer, GPA, bKash Charge",
"Free tools by Pocket Society: Teletalk photo/signature resizer, SSC/HSC GPA calculator, bKash/Nagad cash out calculator, govt job age calculator, image compressor. No upload, no account.",
f"""<section class="hero"><span class="badge">Pocket Society</span><h1>Useful tools. Free forever. Nothing uploaded.</h1>
<p>Built for Bangladesh first, useful everywhere. Every tool runs inside your browser — your photo, marks and money numbers never leave your phone.</p></section>
<div class="grid">{cards}
<div class="card"><h2><a href="https://problemsolver-web.github.io/pocket-scam-shield/">Pocket Scam Shield</a></h2><p>60-second Bangla/English checklist for suspicious calls, links and payment requests. Check before you tap.</p><a class="btn coral" href="https://problemsolver-web.github.io/pocket-scam-shield/">Check a scam</a></div></div>
<h2>Why people trust Pocket Tools</h2><p><strong>Private by design:</strong> static pages, computation on your device, no account and no file upload. <strong>Honest rates:</strong> every fee and rule is date-stamped with its source. <strong>Bangla + English:</strong> made for the way Bangladesh actually searches and shares.</p>
<p class="small">বাংলা সংস্করণ: <a href="bn/">Pocket Tools বাংলা</a></p>""",
schema={"@context":"https://schema.org","@type":"WebSite","name":"Pocket Tools","url":BASE+"/","publisher":{"@type":"Organization","name":"Pocket Society"}})

# PHOTO RESIZER
body="""<h1>Teletalk Photo &amp; Signature Resizer</h1>
<p>Resize your photo to <strong>300×300 px</strong> and signature to <strong>300×80 px</strong> for Teletalk, BCS, NTRCA, primary teacher and other Bangladesh govt job application forms. Your image is processed on your phone only — <strong>never uploaded</strong>.</p>
<div class="card"><label>1. Choose preset</label><select id="preset">
<option value="300,300,100">Photo 300×300 (Teletalk / govt job)</option>
<option value="300,80,60">Signature 300×80 (Teletalk / govt job)</option>
<option value="450,550,150">Photo 450×550 (university admission)</option>
<option value="600,600,200">Photo 600×600</option></select>
<label>2. Choose your image</label><input type="file" id="file" accept="image/*">
<label>Maximum file size (KB)</label><input type="number" id="kb" value="100" min="5" max="2000">
<canvas id="cv" width="300" height="300"></canvas>
<p><button class="btn" id="dl" disabled>Download resized JPG</button></p><p class="result" id="out">Choose an image to begin. / ছবি বেছে নিন।</p></div>
<h2>How it works</h2><p>The tool centre-crops your image to the exact pixel size, then lowers JPG quality step by step until the file fits your KB limit — the two reasons Teletalk forms reject uploads. For signatures, sign with a black pen on white paper, photograph straight-on in daylight, then use the 300×80 preset.</p>
<div class="warn"><strong>Always check your circular.</strong> Photo/signature size and KB limits differ by circular; the numbers in your official circular are final.</div>
"""+faq([("What photo size does Teletalk need?","Most Teletalk govt job forms ask for a 300×300 px photo and 300×80 px signature, usually under 100KB and 60KB. Check your circular to confirm."),
("Is my photo uploaded anywhere?","No. Resizing happens with your browser's canvas on your device. Close the page and nothing remains."),
("Why was my upload rejected?","Usually wrong pixel dimensions, file too large, or a PNG where JPG is required. This tool fixes all three.")])+related("photo-signature-resizer")
body+='<script src="../assets/photo.js"></script>'
page("tools/photo-signature-resizer.html",TOOLS[0][1],TOOLS[0][2],body,alt=("bn","bn/tools/photo-signature-resizer.html"),schema=webapp(TOOLS[0][1],TOOLS[0][2],BASE+"/tools/photo-signature-resizer.html"))

# GPA
grades='<option value="5">A+ (5.00)</option><option value="4">A (4.00)</option><option value="3.5">A- (3.50)</option><option value="3">B (3.00)</option><option value="2">C (2.00)</option><option value="1">D (1.00)</option><option value="0">F (0.00)</option>'
rows="".join(f'<div class="subj"><label>Subject {i}</label><select class="g">{grades}</select></div>' for i in range(1,10))
body=f"""<h1>SSC &amp; HSC GPA Calculator — Bangladesh</h1>
<p>Calculate your GPA out of <strong>5.00</strong> with the 4th (optional) subject bonus. SSC has 9 compulsory subjects, HSC has 6 — pick your exam and enter each grade.</p>
<div class="card"><label>Exam</label><select id="exam"><option value="9">SSC (9 subjects)</option><option value="6">HSC (6 subjects)</option></select>
<div id="subjects">{rows}</div>
<label>4th / optional subject</label><select id="fourth"><option value="-1">No 4th subject</option>{grades}</select>
<p><button class="btn" id="calc">Calculate GPA</button> <button class="btn coral" id="share">Share result card</button></p>
<p class="result" id="out">Your GPA will appear here. / আপনার জিপিএ এখানে দেখাবে।</p></div>
<h2>How SSC/HSC GPA is calculated</h2>
<table><tr><th>Marks</th><th>Grade</th><th>Point</th></tr><tr><td>80–100</td><td>A+</td><td>5.00</td></tr><tr><td>70–79</td><td>A</td><td>4.00</td></tr><tr><td>60–69</td><td>A-</td><td>3.50</td></tr><tr><td>50–59</td><td>B</td><td>3.00</td></tr><tr><td>40–49</td><td>C</td><td>2.00</td></tr><tr><td>33–39</td><td>D</td><td>1.00</td></tr><tr><td>0–32</td><td>F</td><td>0.00</td></tr></table>
<p>GPA = (sum of compulsory grade points + 4th subject bonus) ÷ number of compulsory subjects. Only the 4th-subject points <strong>above 2.00</strong> count as bonus (A+ adds 3.00), the result is capped at 5.00, and an F in any compulsory subject means the exam is failed. Example: SSC with six A+ and three A = 42 points; a 4th-subject A+ adds 3; (42+3) ÷ 9 = <strong>5.00</strong> — you do not need A+ everywhere for GPA 5.</p>
"""+faq([("How many A+ do I need for GPA 5 in SSC?","With an A+ in the 4th subject, six A+ and three A in compulsory subjects is enough: (42+3)÷9 = 5.00."),
("How many A+ for GPA 5 in HSC?","With a 4th-subject A+, three A+ and three A is enough: (27+3)÷6 = 5.00."),
("Is this my official result?","No — it applies the published board rules to the grades you enter. Your board result is final.")])+related("gpa-calculator")
body+='<script src="../assets/gpa.js"></script>'
page("tools/gpa-calculator.html",TOOLS[1][1],TOOLS[1][2],body,alt=("bn","bn/tools/gpa-calculator.html"),schema=webapp(TOOLS[1][1],TOOLS[1][2],BASE+"/tools/gpa-calculator.html"))

# MFS
rates=[("Nagad app (Regular)",12.99),("bKash Priyo Agent (first ৳50,000/month)",13.95),("Nagad *167# / Islamic",15.00),("Rocket agent",16.70),("bKash other agent",18.50),("Rocket DBBL ATM/branch",9.00),("bKash ATM",14.90)]
trows="".join(f"<tr><td>{n}</td><td>৳{r:.2f}</td><td>৳{r*5:.2f}</td><td>৳{r*10:.2f}</td><td>৳{r*25:.2f}</td></tr>" for n,r in rates)
body=f"""<h1>bKash, Nagad &amp; Rocket Cash Out Charge Calculator</h1>
<p>Enter an amount and compare every cash out charge side by side — find the cheapest way before you withdraw. <span class="small">Rates checked 30 December 2026 from provider pages; VAT included where providers state it. The charge on your app confirmation screen is final.</span></p>
<div class="card"><label>Cash out amount (৳)</label><input type="number" id="amt" value="10000" min="10" step="10">
<p><button class="btn" id="calc">Compare charges</button></p><div class="result" id="out"></div></div>
<h2>Cash out charge per ৳1,000</h2>
<table><tr><th>Wallet &amp; method</th><th>Per ৳1,000</th><th>On ৳5,000</th><th>On ৳10,000</th><th>On ৳25,000</th></tr>{trows}</table>
<h2>The Priyo Agent trap</h2><p>bKash lets you save 2 Priyo Agents and cash out up to ৳50,000/month at ৳13.95 per thousand. But if one cash out takes your monthly Priyo total past ৳50,000, the <strong>whole transaction</strong> is charged at ৳18.50 — check your remaining Priyo limit in the app or *247# first.</p>
<p class="warn"><strong>Never share your PIN or OTP</strong> with anyone claiming to help with cash out. <a href="https://problemsolver-web.github.io/pocket-scam-shield/">Check a suspicious message with Pocket Scam Shield →</a></p>
"""+faq([("Which cash out is cheapest in Bangladesh?","At an agent, Nagad app at ৳12.99 per thousand; bKash Priyo Agent is close at ৳13.95 within the monthly limit. Rocket at a DBBL ATM (৳9.00) is cheaper if one is near you."),
("How much charge for bKash cash out 10,000 taka?","৳139.50 from a Priyo Agent within the limit, ৳185 from any other agent."),
("Do charges include VAT?","Providers state VAT is included in these rates. Promotions can change what you pay; the confirmation screen is final.")])+related("bkash-nagad-cashout-calculator")
body+='<script src="../assets/mfs.js"></script>'
page("tools/bkash-nagad-cashout-calculator.html",TOOLS[2][1],TOOLS[2][2],body,alt=("bn","bn/tools/bkash-nagad-cashout-calculator.html"),schema=webapp(TOOLS[2][1],TOOLS[2][2],BASE+"/tools/bkash-nagad-cashout-calculator.html"))

# AGE
body="""<h1>Govt Job Age Calculator — Bangladesh</h1>
<p>Enter your date of birth and the date in your circular (usually “age counted on 1 January” or the application deadline) to see your exact age and BCS/govt-job eligibility.</p>
<div class="card"><div class="row"><div><label>Date of birth</label><input type="date" id="dob"></div>
<div><label>Age counted on</label><input type="date" id="on"></div></div>
<p><button class="btn" id="calc">Calculate age</button></p><p class="result" id="out">Your exact age will appear here.</p></div>
<h2>Age limits at a glance</h2>
<table><tr><th>Job</th><th>Usual age range</th></tr><tr><td>BCS</td><td>21–32 years</td></tr><tr><td>Most govt jobs</td><td>18–32 years</td></tr><tr><td>Quota / freedom-fighter family</td><td>Check circular — relaxations apply</td></tr></table>
<div class="warn">Age-limit rules changed in 2024–2026 (30 → 32). <strong>Your circular is final</strong> — this tool only does the date maths, privately on your device.</div>
"""+faq([("How is age counted for BCS?","The circular states a reference date; your age on that exact date must be within 21–32. Enter that date above."),
("Is my date of birth stored?","No. The calculation runs in your browser and nothing is sent anywhere.")])+related("age-calculator")
body+='<script src="../assets/age.js"></script>'
page("tools/age-calculator.html",TOOLS[3][1],TOOLS[3][2],body,schema=webapp(TOOLS[3][1],TOOLS[3][2],BASE+"/tools/age-calculator.html"))

# COMPRESS
body="""<h1>Compress Image to 20KB / 50KB / 100KB</h1>
<p>Exam and job forms love exact KB limits. Pick a target size, choose your image, download a JPG that fits. <strong>Nothing is uploaded</strong> — compression runs on your device.</p>
<div class="card"><label>Target size</label><select id="preset"><option value="20">20 KB</option><option value="50" selected>50 KB</option><option value="100">100 KB</option><option value="200">200 KB</option></select>
<label>Your image</label><input type="file" id="file" accept="image/*">
<canvas id="cv"></canvas><p><button class="btn" id="dl" disabled>Download compressed JPG</button></p>
<p class="result" id="out">Choose an image to begin.</p></div>
<h2>Tips for form uploads</h2><p>If 20KB looks blurry, crop tightly to the face/signature first — fewer pixels compress far better. Signatures compress best on plain white paper. Need exact pixels too? Use the <a href="photo-signature-resizer.html">Teletalk photo &amp; signature resizer</a>.</p>
"""+faq([("Will quality drop?","Some, necessarily — smaller file means more JPG compression. The tool uses the highest quality that still fits your KB target."),
("Is it really private?","Yes. Your image never leaves your browser tab.")])+related("compress-image-to-kb")
body+='<script src="../assets/compress.js"></script>'
page("tools/compress-image-to-kb.html",TOOLS[4][1],TOOLS[4][2],body,schema=webapp(TOOLS[4][1],TOOLS[4][2],BASE+"/tools/compress-image-to-kb.html"))

# BN pages (genuine Bangla versions of top 3 + hub)
bn_cards="".join(f'<div class="card"><h2><a href="tools/{s}.html">{t}</a></h2><p>{d}</p></div>' for s,t,d in [
 ("photo-signature-resizer","ছবি ও স্বাক্ষর রিসাইজার (300×300 / 300×80)","টেলিটক, বিসিএস ও সরকারি চাকরির ফর্মের জন্য ছবি-স্বাক্ষর সাইজ করুন। আপলোড ছাড়াই, ফোনেই।"),
 ("gpa-calculator","SSC ও HSC জিপিএ ক্যালকুলেটর","চতুর্থ বিষয়ের বোনাসসহ ৫.০০ স্কেলে জিপিএ হিসাব করুন।"),
 ("bkash-nagad-cashout-calculator","বিকাশ, নগদ, রকেট ক্যাশ আউট চার্জ ক্যালকুলেটর","প্রতি হাজারে চার্জ তুলনা করে সবচেয়ে সস্তা উপায় বেছে নিন।")])
page("bn/index.html","বাংলা ফ্রি টুলস — ছবি রিসাইজ, জিপিএ, বিকাশ চার্জ","Pocket Society-র ফ্রি বাংলা টুলস: ছবি ও স্বাক্ষর রিসাইজার, জিপিএ ক্যালকুলেটর, বিকাশ/নগদ ক্যাশ আউট চার্জ। কোনো আপলোড নেই।",
f'<section class="hero"><span class="badge">Pocket Society</span><h1>দরকারি টুলস, সম্পূর্ণ ফ্রি</h1><p>সব হিসাব আপনার ফোনেই হয় — ছবি, নম্বর, টাকার হিসাব কোথাও পাঠানো হয় না।</p></section><div class="grid">{bn_cards}</div><p><a href="../">English version →</a></p>',lang="bn",alt=("en","index.html"))
# BN tool pages reuse EN tool UI with Bangla explanation (tool labels bilingual already)
for slug,title,desc,intro in [
 ("photo-signature-resizer","ছবি ও স্বাক্ষর রিসাইজার 300×300 / 300×80","টেলিটক ও সরকারি চাকরির ফর্মের জন্য ছবি 300×300 ও স্বাক্ষর 300×80 করুন, আপলোড ছাড়াই।",
  "<h1>ছবি ও স্বাক্ষর রিসাইজার</h1><p>টেলিটক, বিসিএস, এনটিআরসিএ ও সরকারি চাকরির আবেদনে ছবি <strong>300×300</strong> ও স্বাক্ষর <strong>300×80</strong> পিক্সেল লাগে। নিচের টুলে ছবি বেছে নিন — ছবি আপনার ফোনেই প্রসেস হবে, কোথাও আপলোড হবে না। সার্কুলারের সাইজই চূড়ান্ত, অবশ্যই মিলিয়ে নিন।</p>"),
 ("gpa-calculator","SSC HSC জিপিএ ক্যালকুলেটর চতুর্থ বিষয়সহ","চতুর্থ বিষয়ের বোনাসসহ SSC/HSC জিপিএ হিসাব করুন ৫.০০ স্কেলে।",
  "<h1>SSC ও HSC জিপিএ ক্যালকুলেটর</h1><p>প্রতিটি বিষয়ের গ্রেড বেছে নিন, চতুর্থ বিষয় থাকলে সেটিও দিন। চতুর্থ বিষয়ের ২.০০-এর বেশি অংশ বোনাস হিসেবে যোগ হয়, সর্বোচ্চ জিপিএ ৫.০০। বোর্ডের রেজাল্টই চূড়ান্ত।</p>"),
 ("bkash-nagad-cashout-calculator","বিকাশ নগদ রকেট ক্যাশ আউট চার্জ ক্যালকুলেটর","প্রতি ১০০০ টাকায় বিকাশ, নগদ, রকেট ক্যাশ আউট চার্জ তুলনা করুন।",
  "<h1>ক্যাশ আউট চার্জ ক্যালকুলেটর</h1><p>টাকার পরিমাণ লিখুন, সব ওয়ালেটের চার্জ একসাথে দেখুন। রেট যাচাই: ৩০ ডিসেম্বর ২০২৬। অ্যাপের কনফার্মেশন স্ক্রিনের চার্জই চূড়ান্ত। PIN/OTP কাউকে দেবেন না।</p>")]:
    src=(ROOT/"tools"/f"{slug}.html").read_text()
    main=src.split("<main>")[1].split("</main>")[0]
    # replace EN intro up to first card with Bangla intro
    main=intro+main[main.find('<div class="card">'):]
    main=main.replace("../assets/","../../assets/")
    page(f"bn/tools/{slug}.html",title,desc,main,lang="bn",alt=("en",f"tools/{slug}.html"),
         schema=webapp(title,desc,f"{BASE}/bn/tools/{slug}.html"))

for name,title,body in [
 ("about","About Pocket Tools","<h1>About Pocket Tools</h1><p>Pocket Tools is a free collection of useful web tools by <strong>Pocket Society</strong>, built Bangladesh-first for a worldwide audience. Every tool runs entirely in your browser: no account, no upload, no selling of data — because we never receive it.</p><p>Sister projects: <a href='https://problemsolver-web.github.io/pocket-scam-shield/'>Pocket Scam Shield</a> (scam checklist), Pocket Relay (ask real people). Found an error in a rate or rule? Rates are date-stamped on each page; official provider/board/circular information always wins.</p>"),
 ("privacy","Privacy Policy","<h1>Privacy Policy</h1><p>Pocket Tools pages are static. Tool inputs (images, grades, amounts, dates) are processed locally in your browser and are not transmitted to us. We do not require accounts. If privacy-light, cookieless analytics are enabled in future, this page will say so before they are used, and they will never include tool inputs. External links go to their own sites under their own policies.</p>"),
 ("terms","Terms of Use","<h1>Terms of Use</h1><p>Tools are free educational utilities provided as-is. Fee rates, grading rules and age limits change: figures are date-stamped, but the official provider, board or circular is final. Pocket Tools is not affiliated with bKash, Nagad, Rocket, Teletalk or any government body; names are used only to describe compatibility. Verify important amounts and eligibility through official channels before acting.</p>")]:
    page(f"{name}.html",title,title+" — Pocket Tools by Pocket Society.",body)

urls=["index.html","bn/index.html"]+[f"tools/{s}.html" for s,_,_ in TOOLS]+[f"bn/tools/{s}.html" for s in ["photo-signature-resizer","gpa-calculator","bkash-nagad-cashout-calculator"]]+["about.html","privacy.html","terms.html"]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}/{u}</loc><lastmod>2026-12-30</lastmod></url>\n" for u in urls)+"</urlset>\n"
(ROOT/"sitemap.xml").write_text(sm)
(ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
print("built",len(urls),"pages")
