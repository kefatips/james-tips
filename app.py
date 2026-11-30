<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Jobs ZW 🇿🇼 | Online Jobs For Zimbabweans</title>
<style>
body{font-family:Arial;background:#f4f4f4;margin:0}
header{background:#006400;color:#fff;padding:25px 15px;text-align:center}
header h1{margin:0;font-size:28px}
header p{color:#FFD700}
.topbar{background:#FFD700;padding:10px;text-align:center;font-weight:bold;font-size:14px}
.container{max-width:850px;margin:15px auto;padding:10px}
.search{width:100%;padding:13px;border-radius:10px;border:1px solid #ccc;font-size:16px;box-sizing:border-box}
.filters{margin:15px 0;display:flex;gap:8px;flex-wrap:wrap}
.filters button{padding:8px 14px;border:none;border-radius:20px;background:#fff;cursor:pointer}
.filters button.active{background:#006400;color:#fff}
.job{background:#fff;padding:18px;border-radius:14px;margin-bottom:15px;box-shadow:0 2px 6px rgba(0,0,0,0.1)}
.job h2{margin:0 0 5px;font-size:20px}
.tag{background:#006400;color:#fff;padding:4px 9px;border-radius:20px;font-size:12px}
.city{background:#eee;padding:4px 9px;border-radius:20px;font-size:12px}
.pay{color:#006400;font-weight:bold;font-size:17px}
.btn{display:inline-block;background:#006400;color:#fff;padding:11px 20px;border-radius:9px;text-decoration:none;margin-top:10px;font-weight:bold}
.btn2{background:#FFD700;color:#000}
footer{text-align:center;padding:25px;color:#777;font-size:13px}
.whatsapp{position:fixed;bottom:20px;right:20px;background:#25D366;color:#fff;padding:14px 18px;border-radius:50px;text-decoration:none;font-weight:bold;box-shadow:0 4px 10px rgba(0,0,0,0.3)}
</style>
</head>
<body>

<header>
<h1>Jobs ZW 🇿🇼</h1>
<p>Online Jobs For Zimbabweans | Harare • Bulawayo • Mutare • Gweru</p>
<p style="color:#fff;font-size:14px">Pay via Payoneer • AirTM • EcoCash • Wise</p>
</header>

<div class="topbar">⚠️ Apply ONLY on official sites. Never pay to get a job!</div>

<div class="container">
<input class="search" id="search" onkeyup="filterJobs()" placeholder="Search... video editing, writing, data entry">

<div class="filters">
<button class="active" onclick="filterCat('All',this)">All</button>
<button onclick="filterCat('Editing',this)">Video Editing</button>
<button onclick="filterCat('Writing',this)">Writing</button>
<button onclick="filterCat('Data',this)">Data Entry</button>
<button onclick="filterCat('AI Task',this)">AI Tasks</button>
</div>

<div id="jobs"></div>
</div>

<a class="whatsapp" href="https://wa.me/263000000000" target="_blank">WhatsApp Us</a>

<footer>
Jobs ZW - Made for Zimbabweans<br>
Harare | Bulawayo | Mutare | Masvingo | Gweru<br>
© 2026 Jobs ZW
</footer>

<script>
const jobs = [
  {
    title: "TikTok Video Editor",
    cat: "Editing",
    company: "Fiverr Client - USA",
    city: "Remote - Zim",
    pay: "$5 - $15 / video",
    payment: "Payoneer / AirTM",
    desc: "Edit TikTok/Reels with CapCut. Add captions, trending sound. Beginners welcome from Harare & Bulawayo.",
    link: "https://www.fiverr.com"
  },
  {
    title: "Virtual Assistant - WhatsApp Admin",
    cat: "Data",
    company: "Upwork Client - UK",
    city: "Remote - Zim",
    pay: "$4 / hour",
    payment: "Wise / Payoneer",
    desc: "Reply to customers, copy data to Google Sheets. Need good English & WhatsApp.",
    link: "https://www.upwork.com"
  },
  {
    title: "AI Labeling / Image Task",
    cat: "AI Task",
    company: "Remotasks",
    city: "Remote - Zim",
    pay: "$1 - $3 / task",
    payment: "AirTM / PayPal",
    desc: "Label pictures, check AI answers. Easiest job to start. No experience needed.",
    link: "https://www.remotasks.com"
  },
  {
    title: "Article Writer - Shona / English",
    cat: "Writing",
    company: "PeoplePerHour",
    city: "Remote - Zim",
    pay: "$10 / article",
    payment: "Payoneer",
    desc: "Write 500-word articles about Zimbabwe, business, lifestyle. Good for students.",
    link: "https://www.peopleperhour.com"
  },
  {
    title: "Facebook Marketplace Seller",
    cat: "Data",
    company: "Local - Harare",
    city: "Harare / Bulawayo",
    pay: "Commission - $50+/week",
    payment: "EcoCash / InnBucks",
    desc: "Sell mitumba, phones, accessories on Facebook Marketplace. We give you photos & prices.",
    link: "https://www.facebook.com/marketplace"
  },
  {
    title: "Caption Writer For YouTubers",
    cat: "Writing",
    company: "Upwork Client - USA",
    city: "Remote - Zim",
    pay: "$3 / video",
    payment: "Payoneer",
    desc: "Write short captions for YouTube Shorts. Easy, 10 mins per video.",
    link: "https://www.upwork.com"
  }
];

let currentCat = 'All';
function showJobs(list){
  document.getElementById('jobs').innerHTML = list.map(j => `
    <div class="job">
      <h2>${j.title}</h2>
      <p><span class="tag">${j.cat}</span> <span class="city">${j.city}</span></p>
      <p><b>${j.company}</b></p>
      <p class="pay">${j.pay}</p>
      <p>💳 Payment: ${j.payment}</p>
      <p>${j.desc}</p>
      <a class="btn" href="${j.link}" target="_blank">Apply Now →</a>
    </div>
  `).join('');
}
function filterCat(cat, btn){
  currentCat = cat;
  document.querySelectorAll('.filters button').forEach(b=>b.classList.remove('active'));
  btn.classList.add('active');
  filterJobs();
}
function filterJobs(){
  let q = document.getElementById('search').value.toLowerCase();
  let filtered = jobs.filter(j => (currentCat==='All' || j.cat===currentCat) && j.title.toLowerCase().includes(q));
  showJobs(filtered);
}
showJobs(jobs);
</script>
</body>
</html>
