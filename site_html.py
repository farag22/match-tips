# -*- coding: utf-8 -*-
"""قالب الموقع: صفحة واحدة بـhash routing فوق site-data.json"""
import json, datetime

BADGE_CSS = ""
SITE_NAME = "كورة لايف"
SITE_NAME_HTML = "كورة<span>لايف</span>"

CSS = """
:root{--bg:#04120c;--card:#0b2419;--card2:#0c2118;--line:#1e4a35;--gold:#f0c869;--green:#4fd1a0;--txt:#e9f6ef;--mut:#8fb5a2}
*{box-sizing:border-box}
body{margin:0;background:radial-gradient(1200px 600px at 50% -200px,#0d3324 0%,#04120c 60%);color:var(--txt);font-family:'Cairo',system-ui,sans-serif;direction:rtl;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.top{position:sticky;top:0;z-index:30;background:rgba(4,18,12,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.topin{max-width:1100px;margin:0 auto;display:flex;align-items:center;gap:14px;padding:10px 14px}
.brand{font-weight:900;font-size:17px;color:var(--gold);white-space:nowrap}
.brand span{color:var(--green)}
.nav{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;flex:1}
.nav::-webkit-scrollbar{display:none}
.nav a{padding:7px 11px;border-radius:10px;font-size:12.5px;color:#bcd9ca;white-space:nowrap}
.nav a.on,.nav a:hover{background:#0e2c1f;color:#fff}
.archlink{display:flex;align-items:center;justify-content:center;gap:8px;margin:14px 0 6px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.09);border-radius:14px;padding:12px 14px;font-size:13px;color:#cfe9db;text-decoration:none}
.archlink .cnt{background:#0e2c1f;color:#8ef0bd;border-radius:8px;padding:1px 7px;font-size:11.5px}
.wrap{max-width:1100px;margin:0 auto;padding:14px 14px 60px}
h1{font-size:22px;margin:6px 0 14px}
h2{font-size:16px;margin:22px 0 10px;display:flex;align-items:center;gap:8px;color:var(--gold)}
h2 .cnt{background:#0e2c1f;color:var(--green);font-size:11px;border-radius:999px;padding:2px 8px}
.grid{display:grid;gap:10px}
.g2{grid-template-columns:repeat(auto-fill,minmax(290px,1fr))}
.g3{grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}
.card{background:linear-gradient(180deg,#0c2419,#0a2015);border:1px solid var(--line);border-radius:16px;padding:12px}
.card:hover{border-color:#2f7a57}
.mrow{display:flex;align-items:center;justify-content:space-between;gap:10px}
.tm{display:flex;flex-direction:column;align-items:center;gap:6px;min-width:78px;font-size:12px;text-align:center}
.tm img{width:30px;height:30px;object-fit:contain}
.sc{font-size:19px;font-weight:900;letter-spacing:1px}
.mid{text-align:center;flex:1}
.stt{font-size:11px;color:var(--mut)}
.stt.live{color:#ff6b8a;font-weight:800}
.lg2{font-size:10.5px;color:var(--mut)}
.kick{color:var(--gold);font-size:11.5px;font-weight:700}
.pill{display:inline-block;background:#0e2c1f;border:1px solid var(--line);border-radius:999px;padding:3px 9px;font-size:11px;color:#bfe0cf}
.seo{padding:4px 2px 10px}
.seo h1{font-size:19px;margin:6px 0 8px}
.seo h2{font-size:15px;margin:12px 0 6px}
.seo a{color:#bfe6d3;text-decoration:none}
.seo ul{margin:6px 0;padding-inline-start:18px}
.seo li{margin:4px 0;font-size:13px;color:#cfe3d8}
.seo table{width:100%;border-collapse:collapse;font-size:12px;margin-top:6px}
.seo th,.seo td{padding:4px 6px;border-bottom:1px solid #14372a;text-align:right;color:#cfe3d8}
.adslot{margin:10px 0;min-height:0;overflow:hidden;border-radius:14px}
.adslot:empty{display:none;margin:0}

.pill.gold{background:rgba(240,200,105,.14);border-color:rgba(240,200,105,.5);color:#f0c869;font-weight:700}
.heroart{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.9;pointer-events:none}
.hero>*{position:relative;z-index:1}
.hero{position:relative;overflow:hidden;border-radius:22px;padding:22px 18px 20px;margin:8px 0 16px;background:linear-gradient(150deg,#12452f 0%,#0b2b20 58%,#08201a 100%);border:1px solid rgba(240,200,105,.22);box-shadow:0 22px 44px -26px rgba(0,0,0,.95),inset 0 1px 0 rgba(255,255,255,.07)}
.hero:after{content:"";position:absolute;top:-70px;left:-40px;width:210px;height:210px;border-radius:50%;background:radial-gradient(circle,rgba(240,200,105,.30),transparent 62%);pointer-events:none}
.hero h1{font-size:25px;line-height:1.28;margin:0 0 8px;color:#fff;letter-spacing:-.2px}
.hero .sub{font-size:12.5px;color:#a8c9b8;line-height:1.7}
.hero .cta{display:inline-block;margin-top:15px;background:linear-gradient(180deg,#f9d98c,#e0ae3e);color:#0a2a1d;font-weight:800;padding:11px 18px;border-radius:999px;font-size:13px;box-shadow:0 10px 22px -12px rgba(240,200,105,.9)}
.hero .hstats{display:flex;gap:8px;margin-top:14px;flex-wrap:wrap}
.hero .hst{flex:1 1 30%;min-width:92px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08);border-radius:14px;padding:9px 10px;text-align:center}
.hero .hst b{display:block;font-size:17px;color:#f0c869}
.hero .hst span{font-size:10.5px;color:#9dbdaf}
.kickbox{margin-top:14px;padding:12px 14px;border-radius:16px;background:rgba(0,0,0,.28);border:1px solid rgba(240,200,105,.28);text-align:center}
.kiclab{font-size:11.5px;color:#cfe6d8}
.kictime{font-size:24px;font-weight:900;color:#f0c869;letter-spacing:1px;margin:4px 0 2px;font-variant-numeric:tabular-nums}
.kicsub{font-size:10.5px;color:#8fb3a2}
.pcard{position:relative}
.pcard.pbig{border-color:rgba(240,200,105,.35);box-shadow:0 18px 40px -28px rgba(240,200,105,.55)}
.pickline{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:12px}
.picktag{font-weight:800;font-size:13.5px;color:#f0c869}
.confpill{background:rgba(240,200,105,.14);border:1px solid rgba(240,200,105,.45);color:#f0c869;font-size:11px;font-weight:700;padding:3px 9px;border-radius:999px}
.why{margin-top:10px;font-size:11.5px;line-height:1.9;color:#a9c9ba;border-top:1px solid rgba(255,255,255,.07);padding-top:8px}
.reccard{margin:12px 0 4px;padding:18px;border-radius:20px;background:linear-gradient(150deg,#123f2c,#0a241a);border:1px solid rgba(240,200,105,.28);text-align:center;box-shadow:0 20px 40px -30px rgba(0,0,0,.9)}
.recnum{font-size:34px;font-weight:900;color:#f0c869;line-height:1}
.reclab{font-size:12.5px;color:#cfe6d8;margin-top:4px}
.recmeta{font-size:11px;color:#8fb3a2;margin-top:6px;line-height:1.8}
.recchips{display:flex;gap:6px;justify-content:center;margin-top:10px;flex-wrap:wrap}
.rchip{width:24px;height:24px;border-radius:50%;display:grid;place-items:center;font-size:12px;font-weight:800}
.rchip.hit{background:rgba(126,227,180,.16);color:#7fe3b4;border:1px solid rgba(126,227,180,.4)}
.rchip.miss{background:rgba(255,143,163,.14);color:#ff8fa3;border:1px solid rgba(255,143,163,.4)}
.card{transition:transform .16s ease,box-shadow .16s ease,border-color .16s ease}
.card:active{transform:scale(.985)}
.card.live{border-color:rgba(240,200,105,.45);box-shadow:0 0 0 1px rgba(240,200,105,.14),0 16px 34px -22px rgba(240,200,105,.55)}
.bwrap{width:42px;height:42px;border-radius:50%;display:grid;place-items:center;flex:0 0 auto;background:radial-gradient(circle at 34% 28%,rgba(255,255,255,.13),rgba(0,0,0,.28));border:1px solid rgba(255,255,255,.10)}
.stt.live{position:relative}
.stt.live:before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:#ff5f73;margin-inline-end:5px;animation:livepulse 1.6s infinite}
@keyframes livepulse{0%{box-shadow:0 0 0 0 rgba(255,95,115,.65)}70%{box-shadow:0 0 0 7px rgba(255,95,115,0)}100%{box-shadow:0 0 0 0 rgba(255,95,115,0)}}
h2{position:relative;padding-inline-start:12px}
h2:before{content:"";position:absolute;inset-inline-start:0;top:50%;transform:translateY(-50%);width:4px;height:16px;border-radius:3px;background:linear-gradient(180deg,#f9d98c,#c9962f)}

.bar{display:flex;height:7px;border-radius:7px;overflow:hidden;margin:9px 0 5px;background:#102a1e}
.bar i{display:block;height:100%}
.b1{background:var(--gold)}.b2{background:#5b7d8c}.b3{background:var(--green)}
.legd{display:flex;justify-content:space-between;font-size:10.5px;color:var(--mut)}
table{width:100%;border-collapse:collapse;font-size:12.5px}
th{font-size:10.5px;color:var(--mut);font-weight:600;padding:8px 6px;text-align:center;border-bottom:1px solid var(--line)}
td{padding:8px 6px;text-align:center;border-bottom:1px solid #12301f}
tr:last-child td{border:0}
td.nm{text-align:right;display:flex;align-items:center;gap:7px}
td.nm img{width:18px;height:18px}
tr.zone1 td{background:rgba(79,209,160,.06)}
tr.zone2 td{background:rgba(240,200,105,.05)}
.lgrid a{display:flex;align-items:center;justify-content:space-between;gap:8px}
.lgrid .nm{font-size:13px;font-weight:700}
.hdr{display:flex;gap:12px;align-items:center;margin:8px 0 16px}
.hdr img{width:54px;height:54px}
.hdr .t{font-size:20px;font-weight:900}
.small{font-size:11.5px;color:var(--mut)}
.warn{background:rgba(240,200,105,.08);border:1px solid rgba(240,200,105,.35);border-radius:12px;padding:9px 12px;font-size:11.5px;color:#f4dfae;margin:14px 0}
.news .n{border-bottom:1px solid #12301f;padding:12px 0}
.news .n:last-child{border:0}
.news .ttl{font-size:14px;font-weight:800;margin-bottom:5px}
.news .body{font-size:12.5px;color:#cfe6da;line-height:1.75}
.news .src{font-size:10.5px;color:var(--mut);margin-top:6px}
.srow{display:grid;grid-template-columns:38px 1fr 38px;grid-template-areas:"hv tr av" "lb lb lb";gap:3px 8px;padding:6px 0;border-bottom:1px solid #12301f;align-items:center}
.srow:last-child{border:0}
.sv{font-size:11px;font-weight:800;text-align:center;direction:ltr}
.strack{grid-area:tr;display:flex;height:6px;border-radius:6px;overflow:hidden;background:#102a1e}
.strack .sh{background:var(--gold);height:100%}.strack .sa{background:var(--green);height:100%}
.slab{grid-area:lb;font-size:9.5px;color:var(--mut);text-align:center}
.srow .sv:first-child{grid-area:hv}.srow .sv:last-of-type{grid-area:av}
.chips{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0}
.chip{background:var(--card2);border:1px solid var(--line);border-radius:14px;padding:9px;text-align:center;font-size:11px}
.chip b{display:block;color:var(--mut);font-weight:600;font-size:10px;margin:3px 0}
.chip .cv{font-weight:900;direction:ltr;font-size:12.5px}
footer{border-top:1px solid var(--line);margin-top:26px;padding:18px 0;font-size:11px;color:var(--mut);text-align:center}
.empty{color:var(--mut);font-size:12.5px;padding:16px;text-align:center}
@media(max-width:520px){h1{font-size:19px}.brand{font-size:15px}.tm{min-width:64px;font-size:11px}}

.askbtn{position:fixed;bottom:14px;left:14px;z-index:40;background:linear-gradient(180deg,#f0c869,#d9a83c);color:#20160a;border-radius:999px;padding:9px 14px;font-weight:900;font-size:12px;box-shadow:0 10px 24px -8px rgba(0,0,0,.7)}
.qin{width:100%;background:#08190f;border:1px solid var(--line);border-radius:12px;padding:11px 13px;color:var(--txt);font-family:inherit;font-size:13px;outline:none}
.ans{white-space:pre-wrap;font-size:12.5px;line-height:1.9;color:#d7ecdf;margin-top:12px}

.stamp{font-size:11px;color:var(--mut);margin:8px 2px 0;text-align:left}
.stamp.old{color:#f0c869}

.stalebar{background:rgba(240,200,105,.12);border:1px solid rgba(240,200,105,.45);color:#f6e3b6;border-radius:12px;padding:9px 12px;font-size:11.5px;margin:8px 0}

.bdg{background-image:url(@BADGES@);display:inline-block;width:24px;height:24px;flex:0 0 auto;border-radius:4px;background-repeat:no-repeat;background-size:24px auto;background-color:transparent}
.tm .bdg{transform:scale(1.15)}
.bdg.mono{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;background:radial-gradient(circle at 32% 26%,#1e5942 0%,#123726 55%,#0c271c 100%);border:1px solid rgba(240,200,105,.5);color:#f0c869;font-size:11px;font-weight:800;font-style:normal;letter-spacing:0;line-height:1;box-shadow:0 1px 2px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.08);text-shadow:0 1px 1px rgba(0,0,0,.4)}
"""

JS = r"""
const D = JSON.parse(document.getElementById('site-data').textContent);
const AR_T = {pre:'لم تبدأ',in:'مباشر',post:'انتهت'};
const fmt = iso => { const d=new Date(iso); return d.toLocaleTimeString('ar-EG',{hour:'2-digit',minute:'2-digit',timeZone:'Africa/Cairo'}); };
const dkey = iso => new Date(iso).toLocaleDateString('en-CA',{timeZone:'Africa/Cairo'});
const today = D.today;
const esc = s => (s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const TILE = D.btile||24;
function mono(name){
  let t=(name||'?').replace(/\s+/g,' ').trim();
  if(t.startsWith('ال') && t.length>4) t=t.slice(2);
  if(t.startsWith('لل') && t.length>4) t=t.slice(2);
  return '<i class="bdg mono" title="'+esc(name||'')+'">'+esc(t.slice(0,1))+'</i>';
}
function badge(bi,name){
  if(bi==null||bi<0) return mono(name);
  return '<i class="bdg" style="background-position:0 '+(-bi*TILE)+'px"></i>';
}
const lgName = s => (D.leagues.find(l=>l.slug===s)||{}).name||s;
const adSlot = n => '<div class="adslot" data-slot="'+n+'"></div>';

function effState(m){
  if(m.st!=='in') return m.st;
  const t = new Date(m.kick).getTime();
  if(!isFinite(t)) return m.st;
  return (Date.now() - t > 3*3600*1000) ? 'post' : 'in';
}
function matchCard(m){
  const live = effState(m)==='in';
  const st = effState(m);
  const score = (st==='pre') ? 'VS' : ((m.hs??'-')+' - '+(m.as??'-'));
  const stt = live ? ('<span class="stt live">'+esc(m.dt||'مباشر')+'</span>') : (st==='post'?'<span class="stt">انتهت</span>':'<span class="kick">'+fmt(m.kick)+'</span>');
  const attrs = m.id ? (' data-ev="'+m.id+'" data-lg="'+m.lg+'" data-state="'+st+'"') : '';
  return '<a class="card'+(live?' live':'')+'" href="#/match/'+m.id+'"'+attrs+'><div class="mrow"><span class="lg2">'+esc(m.lgn)+'</span>'+stt+'</div>'+
   '<div class="mrow" style="margin-top:12px"><div class="tm"><span class="bwrap">'+badge(m.hbi,m.h)+'</span><span>'+esc(m.h)+'</span></div>'+
   '<div class="mid"><div class="sc" style="font-size:19px">'+score+'</div></div>'+
   '<div class="tm"><span class="bwrap">'+badge(m.abi,m.a)+'</span><span>'+esc(m.a)+'</span></div></div></a>';
}

function matchList(list){
  if(!list.length) return '<div class="empty">مفيش مباريات في الفترة دي.</div>';
  const byLg = {};
  list.forEach(m=>{(byLg[m.lg]=byLg[m.lg]||[]).push(m)});
  return Object.keys(byLg).map(slug=>'<h2>'+esc(lgName(slug))+' <span class="cnt">'+byLg[slug].length+'</span></h2><div class="grid g2">'+byLg[slug].map(matchCard).join('')+'</div>').join('');
}

function tableHTML(rows,slug){
  return '<div class="card" style="padding:6px 4px"><table><thead><tr><th>#</th><th style="text-align:right">الفريق</th><th>لعب</th><th>ف</th><th>ت</th><th>خ</th><th>له</th><th>عليه</th><th>نقاط</th></tr></thead><tbody>'+
   rows.map((r,i)=>'<tr class="'+(i<4?'zone1':(i<6?'zone2':''))+'"><td>'+(i+1)+'</td><td class="nm"><a href="#/team/'+slug+'/'+r.id+'" style="display:flex;align-items:center;gap:7px">'+badge(r.bi,r.n)+esc(r.n)+'</a></td><td>'+(r.gp|0)+'</td><td>'+(r.w|0)+'</td><td>'+(r.d|0)+'</td><td>'+(r.l|0)+'</td><td>'+(r.gf|0)+'</td><td>'+(r.ga|0)+'</td><td><b>'+(r.pts|0)+'</b></td></tr>').join('')+
   '</tbody></table></div>';
}

function scorersHTML(slug){
  const s=(D.scorers||{})[slug]||[];
  if(!s.length) return '<div class="empty">ترتيب الهدافين مش متاح للدوري ده من المصدر المجاني.</div>';
  return '<div class="card" style="padding:6px 4px"><table><thead><tr><th>#</th><th style="text-align:right">اللاعب</th><th>أهداف</th></tr></thead><tbody>'+
   s.map((p,i)=>'<tr><td>'+(i+1)+'</td><td class="nm">'+(p.photo?'<img src="'+p.photo+'" loading="lazy" alt="">':'')+esc(p.name)+'</td><td><b>'+p.goals+'</b></td></tr>').join('')+'</tbody></table></div>';
}

function nextKick(){
  const now = Date.now();
  const nx = (D.matches||[]).filter(m=>effState(m)==='pre' && m.kick && new Date(m.kick).getTime()>now)
    .sort((a,b)=>new Date(a.kick)-new Date(b.kick))[0];
  if(!nx) return '';
  return '<div class="kickbox" data-ts="'+esc(nx.kick)+'" data-h="'+esc(nx.h)+'" data-a="'+esc(nx.a)+'">'+
    '<div class="kiclab">أقرب ماتش · '+esc(nx.h)+' × '+esc(nx.a)+'</div>'+
    '<div class="kictime" id="kictime">--:--:--</div>'+
    '<div class="kicsub">باقي على صافرة البداية</div></div>';
}
function tickKick(){
  const b=document.querySelector('.kickbox'); if(!b) return;
  const el=document.getElementById('kictime'); if(!el) return;
  const ts=new Date(b.getAttribute('data-ts')).getTime()-Date.now();
  if(ts<=0){ el.textContent='بدأت'; return; }
  const h=Math.floor(ts/3600000), m=Math.floor(ts%3600000/60000), sec=Math.floor(ts%60000/1000);
  el.textContent=(h>0? h+':':'')+String(m).padStart(2,'0')+':'+String(sec).padStart(2,'0');
}
function viewHome(){
  const live = D.matches.filter(m=>effState(m)==='in');
  const tod = D.matches.filter(m=>dkey(m.kick)===today && effState(m)!=='post');
  const done = D.matches.filter(m=>effState(m)==='post');
  const nxt = D.matches.filter(m=>dkey(m.kick)>today);
  const liveN = live.length, totalN = D.matches.length;
  let h = '<div class="hero"><svg class=\"heroart\" viewBox=\"0 0 400 200\" preserveAspectRatio=\"xMidYMid slice\" aria-hidden=\"true\"><defs><radialGradient id=\"fl\" cx=\"50%\" cy=\"0%\" r=\"80%\"><stop offset=\"0%\" stop-color=\"#3ee08f\" stop-opacity=\".55\"/><stop offset=\"60%\" stop-color=\"#0d3a28\" stop-opacity=\"0\"/></radialGradient><linearGradient id=\"pt\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0%\" stop-color=\"#14523a\"/><stop offset=\"100%\" stop-color=\"#08241a\"/></linearGradient></defs><rect width=\"400\" height=\"200\" fill=\"url(#fl)\"/><path d=\"M0 200 L0 120 Q200 78 400 120 L400 200 Z\" fill=\"url(#pt)\"/><g stroke=\"#8ef0bd\" stroke-opacity=\".35\" stroke-width=\"1.4\" fill=\"none\"><path d=\"M200 96 L200 200\"/><ellipse cx=\"200\" cy=\"104\" rx=\"52\" ry=\"17\"/><path d=\"M60 200 L60 150 Q200 120 340 150 L340 200\"/><rect x=\"128\" y=\"146\" width=\"144\" height=\"54\" rx=\"2\"/></g><g fill=\"#f0c869\" fill-opacity=\".9\"><circle cx=\"52\" cy=\"30\" r=\"2.2\"/><circle cx=\"120\" cy=\"18\" r=\"1.6\"/><circle cx=\"300\" cy=\"24\" r=\"2\"/><circle cx=\"360\" cy=\"44\" r=\"1.5\"/></g></svg><h1>مباريات النهاردة</h1><div class="sub">كل مباريات اليوم في الدوريات الكبرى والعربية، بتوقيت القاهرة، مع توقع تحليلي لكل مباراة.</div>'+
    '<div class="hstats"><div class="hst"><b>'+totalN+'</b><span>مباراة النهاردة</span></div><div class="hst"><b>'+liveN+'</b><span>مباشر الآن</span></div><div class="hst"><b>'+D.leagues.length+'</b><span>دوري</span></div></div>'+
    nextKick()+
    '<a class="cta" href="#/predictions">شوف توقعات النهاردة</a></div>'+adSlot('home-top');
  if(live.length) h += '<h2>مباشر الآن <span class="cnt" id="livecount">'+live.length+'</span></h2><div class="grid g2">'+live.map(matchCard).join('')+'</div>';
  h += matchList(tod.filter(m=>effState(m)!=='in'));
  if(done.length) h += '<a class="cta archlink" href="#/archive">أرشيف النتائج — <span class="cnt">'+done.length+'</span> ماتش خلص ›</a>';
  if(nxt.length) h += '<h2>مباريات قادمة</h2><div class="grid g2">'+nxt.map(matchCard).join('')+'</div>';
  h += '<h2>الدوريات</h2><div class="grid g3 lgrid">'+D.leagues.slice(0,18).map(l=>'<a class="card" href="#/league/'+l.slug+'"><span class="nm">'+esc(l.name)+'</span><span class="pill">›</span></a>').join('')+'</div>';
  const tl = D.tables['eng.1'] || D.tables[Object.keys(D.tables)[0]];
  if(tl) h += '<h2>جدول '+(D.tables['eng.1']?'الدوري الإنجليزي':esc(lgName(Object.keys(D.tables)[0])))+'</h2>'+tableHTML(tl.slice(0,8),'eng.1');
  h += '<div class="warn">الأرقام والتوقعات تحليلية ومش ضمان، ومفيش أي نصيحة مالية أو مراهنات.</div>';
  return h;
}

function viewArchive(slug){
  const all = D.matches.filter(m=>effState(m)==='post');
  const ms = slug ? all.filter(m=>m.lg===slug) : all;
  let h = '<h1>أرشيف النتائج'+(slug?' — '+esc(lgName(slug)):'')+'</h1><div class="sub">كل ماتش خلص بنتيجته. الرئيسية فيها اللي جاي واللي شغال دلوقتي، والأرشيف هنا.</div>';
  const lgs = D.leagues.filter(l=>all.some(m=>m.lg===l.slug));
  if(lgs.length) h += '<div class="grid g3 lgrid">'+lgs.slice(0,18).map(l=>'<a class="card" href="#/archive/'+l.slug+'"><span class="nm">'+esc(l.name)+'</span><span class="pill">›</span></a>').join('')+'</div>';
  if(!ms.length) return h+'<div class="empty">مفيش نتائج مؤرشفة لحد دلوقتي.</div>';
  const byDay={};
  ms.slice().sort((a,b)=>(b.kick||'').localeCompare(a.kick||'')).forEach(m=>{(byDay[dkey(m.kick)]=byDay[dkey(m.kick)]||[]).push(m)});
  Object.keys(byDay).sort().reverse().forEach(d=>{
    h += '<h2>'+d+' <span class="cnt">'+byDay[d].length+'</span></h2><div class="grid g2">'+byDay[d].map(matchCard).join('')+'</div>';
  });
  h += '<a class="cta archlink" href="#/">الرئيسية — مباريات النهاردة واللي جاي ›</a>';
  return h;
}

function viewLeagues(){
  return '<h1>الدوريات والبطولات</h1><div class="grid g3 lgrid">'+D.leagues.map(l=>'<a class="card" href="#/league/'+l.slug+'"><span class="nm">'+esc(l.name)+'</span><span class="pill">›</span></a>').join('')+'</div>';
}

function viewLeague(slug){
  const rows = D.tables[slug];
  const ms = D.matches.filter(m=>m.lg===slug);
  const tod = ms.filter(m=>dkey(m.kick)===today && m.st!=='post');
  const done = ms.filter(m=>m.st==='post');
  let h='<h1>'+esc(lgName(slug))+'</h1>';
  if(rows) h += '<h2>جدول الترتيب</h2>'+tableHTML(rows,slug);
  else h += '<div class="empty">جدول الترتيب مش متاح للدوري ده من المصدر المجاني.</div>';
  h += adSlot('league-mid')+'<h2>الهدافون</h2>'+scorersHTML(slug);
  if(tod.length) h += '<h2>مباريات اليوم</h2><div class="grid g2">'+tod.map(matchCard).join('')+'</div>';
  if(done.length) h += '<a class="cta archlink" href="#/archive/'+slug+'">أرشيف نتائج '+esc(lgName(slug))+' — <span class="cnt">'+done.length+'</span> ماتش ›</a>';
  return h;
}

function viewTeam(slug,id){
  const rows = (D.tables[slug]||[]);
  const idx = rows.findIndex(r=>r.id===id);
  const r = idx>=0?rows[idx]:null;
  const ms = D.matches.filter(m=>m.lg===slug&&(m.hid===id||m.aid===id));
  let h = r? '<div class="hdr">'+badge(r.bi,r.n)+'<div><div class="t">'+esc(r.n)+'</div><div class="small">'+esc(lgName(slug))+(idx>=0?' · المركز '+(idx+1):'')+'</div></div></div>' : '<h1>'+esc(lgName(slug))+'</h1>';
  if(r) h += '<div class="card"><div class="legd"><span>لعب '+(r.gp|0)+'</span><span>فوز '+(r.w|0)+'</span><span>تعادل '+(r.d|0)+'</span><span>خسارة '+(r.l|0)+'</span><span>له '+(r.gf|0)+'</span><span>عليه '+(r.ga|0)+'</span><span>نقاط '+(r.pts|0)+'</span></div></div>';
  h += '<h2>مباريات الفريق</h2>'+(ms.length?'<div class="grid g2">'+ms.map(matchCard).join('')+'</div>':'<div class="empty">مفيش مباريات في الفترة المعروضة.</div>');
  h += '<div id="teamextra" data-slug="'+slug+'" data-id="'+id+'"><div class="empty">بنحمّل آخر النتائج…</div></div>';
  h += '<div id="squad" data-slug="'+slug+'" data-id="'+id+'"></div>';
  return h;
}

function formBadges(f){
  if(!f||!f.length) return '—';
  return f.map(x=>'<span style="display:inline-block;width:17px;height:17px;line-height:17px;text-align:center;border-radius:5px;font-size:10px;margin-inline-start:2px;background:'+(x==='W'?'#14523a;color:#8ef0bd':(x==='D'?'#2b2f2a;color:#cfd6d2':'#4a1f24;color:#f0a3ad'))+'">'+(x==='W'?'ف':(x==='D'?'ت':'خ'))+'</span>').join('');
}
function cmpCard(m, title, rows, note){
  const head = '<div class="mrow" style="justify-content:space-between;margin-bottom:8px"><div class="tm" style="font-size:12px">'+badge(m.hbi,m.h)+'<span>'+esc(m.h)+'</span></div>'+
    '<div class="small" style="align-self:center">'+esc(title)+'</div>'+
    '<div class="tm" style="font-size:12px">'+badge(m.abi,m.a)+'<span>'+esc(m.a)+'</span></div></div>';
  return '<div class="card" style="padding:12px">'+head+statsHTML(rows,m.h,m.a,true)+'</div>'+(note?'<div class="small" style="margin-top:8px">'+note+'</div>':'');
}
function predTable(m){
  const p=m.pr;
  if(!p||p.nodata) return '<div class="card"><div class="empty">البيانات مش كافية لحساب نسبة للمباراة دي. محتاجين ٥ ماتشات على الأقل لكل فريق في جدول الدوري.</div></div>';
  const rows=[];
  const push=(label,hv,av)=>{ const a=parseFloat(hv), b=parseFloat(av); let w=50; if(isFinite(a)&&isFinite(b)&&(a+b)>0) w=a/(a+b)*100; rows.push([String(hv),String(av),Math.round(w*10)/10,label]); };
  push('أهداف متوقعة (تقدير)', p.lh!=null?p.lh.toFixed(2):'—', p.la!=null?p.la.toFixed(2):'—');
  push('أهداف مسجلة في الماتش', p.gh!=null?p.gh.toFixed(2):'—', p.ga!=null?p.ga.toFixed(2):'—');
  push('أهداف مستقبلة في الماتش', p.gah!=null?p.gah.toFixed(2):'—', p.gaa!=null?p.gaa.toFixed(2):'—');
  const fh=(m.ex&&m.ex.fh)||[], fa=(m.ex&&m.ex.fa)||[];
  if(fh.length||fa.length) rows.push([formBadges(fh),formBadges(fa),50,'فورمة آخر ٥']);
  const h2h=(m.ex&&m.ex.h2h)||[];
  if(h2h.length){
    const hw=h2h.filter(r=>r[2]!=null&&r[3]!=null&&+r[2]>+r[3]).length;
    const aw=h2h.filter(r=>r[2]!=null&&r[3]!=null&&+r[3]>+r[2]).length;
    push('فوز في آخر '+h2h.length+' مواجهة', hw, aw);
  }
  if(p.pos_h&&p.pos_a) push('المركز في الجدول', p.pos_h, p.pos_a);
  if(p.pts_h!=null&&p.pts_a!=null) push('النقاط', p.pts_h, p.pts_a);
  let h = '<h2>إحصائيات التوقع</h2>'+cmpCard(m,'قبل الماتش',rows,'كل الأرقام دي من جدول الدوري للموسم الحالي ومن سجل المواجهات، وأفضلية الأرض (المضيف ×١.٣٣ والضيف ×١.١٠) داخلة في الأهداف المتوقعة. النسبة تقدير محسوب، مش ضمان.');
  if(m.ex&&m.ex.ms&&m.ex.ms.length){
    const mr=m.ex.ms.map(r=>{ const a=r[1], b=r[2]; const tot=a+b; const w=tot>0? a/tot*100 : 50;
      const f=x=>r[3]==='%'? (Math.round(x*10)/10)+'%' : String(Math.round(x*10)/10).replace(/\.0$/,'');
      return [f(a),f(b),Math.round(w*10)/10,r[0]]; });
    h += '<h2>إحصائيات الماتش</h2>'+cmpCard(m,'من المصدر',mr,'أرقام الماتش نفسه من ESPN (المصدر المجاني)، مش تقديرات.');
  }
  return h;
}

function viewMatch(id){
  const m = D.matches.find(x=>x.id===id);
  if(!m) return '<div class="empty">المباراة مش موجودة في البيانات الحالية.</div>';
  const p = m.pr;
  const ms = effState(m);
  let h = '<div class="card"><div class="mrow"><span class="lg2">'+esc(m.lgn)+'</span>'+(ms==='in'?'<span class="stt live">'+esc(m.dt||'مباشر')+'</span>':(ms==='post'?'<span class="stt">انتهت</span>':'<span class="kick">'+fmt(m.kick)+'</span>'))+'</div>'+
   '<div class="mrow" style="margin:16px 0"><div class="tm">'+badge(m.hbi,m.h)+'<span>'+esc(m.h)+'</span></div>'+
   '<div class="mid"><div class="sc" style="font-size:26px">'+(ms==='pre'?'VS':((m.hs??'-')+' - '+(m.as??'-')))+'</div><div class="small">'+(ms==='post'?'انتهت':(ms==='in'?esc(m.dt||'مباشر'):fmt(m.kick)+' بتوقيت القاهرة'))+'</div></div>'+
   '<div class="tm">'+badge(m.abi,m.a)+'<span>'+esc(m.a)+'</span></div></div></div>';
  if(p){
    h += '<h2>التوقع</h2><div class="card"><div class="bar"><i class="b1" style="width:'+(p.hp*100).toFixed(1)+'%"></i><i class="b2" style="width:'+(p.dp*100).toFixed(1)+'%"></i><i class="b3" style="width:'+(p.ap*100).toFixed(1)+'%"></i></div>'+
     '<div class="legd"><span>'+esc(m.h)+' '+Math.round(p.hp*100)+'%</span><span>تعادل '+Math.round(p.dp*100)+'%</span><span>'+esc(m.a)+' '+Math.round(p.ap*100)+'%</span></div>'+
     '<div style="margin-top:12px"><b>'+esc(p.pick)+'</b> · النتيجة المتوقعة '+p.score+' · احتمال '+Math.round(Math.max(p.hp,p.dp,p.ap)*100)+'%</div>'+
     '<div class="small" style="margin-top:8px">'+(p.why||[]).map(w=>'· '+esc(w)).join('<br>')+'</div></div>';
    h += '<h2>إحصائيات التوقع</h2>'+predTable(m);
    if(p.stats) h += '<h2>متوسط آخر ٥ مباريات</h2>'+statsHTML(p.stats, m.h, m.a);
    h += '<div class="warn">التوقع تحليلي مش ضمان، ومفيش أي نصيحة مالية أو مراهنات.</div>';
  }
  if(m.ex) h += exHTML(m.ex);
  else h += '<div id="matchextra" data-id="'+esc(m.id||'')+'" data-lg="'+esc(m.lg||'')+'"></div>';
  return h;
}

const POS={G:'حارس',GK:'حارس',D:'مدافع',DEF:'مدافع',M:'وسط',MID:'وسط',FWD:'مهاجم',A:'مهاجم',CD:'قلب دفاع','CD-L':'قلب دفاع أيسر','CD-R':'قلب دفاع أيمن',CB:'قلب دفاع',
 LB:'ظهير أيسر',RB:'ظهير أيمن',LWB:'ظهير أيسر',RWB:'ظهير أيمن',DM:'وسط مدافع',CDM:'وسط مدافع',
 CM:'وسط','CM-L':'وسط أيسر','CM-R':'وسط أيمن',AM:'صانع ألعاب','AM-L':'صانع ألعاب أيسر','AM-R':'صانع ألعاب أيمن',
 LM:'جناح أيسر',RM:'جناح أيمن',LW:'جناح أيسر',RW:'جناح أيمن',F:'مهاجم',CF:'مهاجم',ST:'مهاجم صريح',S:'مهاجم'};
function posName(a){ return POS[a]||a||''; }
function exHTML(ex){
  let out='';
  if(ex.h2h && ex.h2h.length){
    out+='<h2>المواجهات المباشرة</h2><div class="card" style="padding:8px 12px">'+
      '<div class="small" style="padding-bottom:6px">'+esc(ex.h2t||'آخر المواجهات')+'</div>'+
      ex.h2h.map(r=>'<div class="mrow" style="padding:6px 0;border-bottom:1px solid #12301f"><span class="small">'+esc(r[0])+'</span><span>'+esc(r[1])+'</span><span class="sc" style="font-size:14px">'+((r[2]!=null?r[2]:'-')+' - '+(r[3]!=null?r[3]:'-'))+'</span><span>'+esc(r[4])+'</span></div>').join('')+'</div>';
  }
  if(ex.lin && ex.lin.length){
    out+='<h2>التشكيل</h2><div class="card">'+ex.lin.map(t=>
      '<div style="margin-bottom:12px"><div class="mrow" style="justify-content:space-between;margin-bottom:6px"><b>'+esc(t.t)+'</b><span class="small">'+esc(t.f||'')+'</span></div>'+
      (t.p||[]).map(p=>'<div class="mrow" style="padding:3px 0;font-size:12px"><span class="small" style="width:24px">'+esc(p[0])+'</span><span>'+esc(p[1])+'</span><span class="small" style="margin-inline-start:auto">'+esc(posName(p[2]))+'</span></div>').join('')+'</div>').join('')+
      '<div class="small">التشكيل من المصدر المجاني، وممكن يتغيّر قبل صفرة البداية.</div></div>';
  }
  return out;
}

function matchExtra(){
  const box=document.getElementById('matchextra'); if(!box) return;
  const id=box.getAttribute('data-id'), lg=box.getAttribute('data-lg');
  if(!id||!lg){ box.innerHTML=''; return; }
  fetch('https://site.web.api.espn.com/apis/site/v2/sports/soccer/'+lg+'/summary?event='+id)
   .then(r=>r.json()).then(d=>{
     let out='';
     const ss=(d.seasonseries||[]).filter(x=>x&&x.events&&x.events.length)[0];
     if(ss){
       out+='<h2>المواجهات المباشرة</h2><div class="card" style="padding:8px 12px">'+
        '<div class="small" style="padding-bottom:6px">'+esc(ss.shortSummary||'آخر المواجهات')+(ss.summary?' · '+esc(ss.summary):'')+'</div>'+
        ss.events.slice(0,6).map(ev=>{
          const c=(ev.competitions||[])[0]||{}; const cs=c.competitors||[];
          const home=cs.find(x=>x.homeAway==='home')||cs[0]||{}, away=cs.find(x=>x.homeAway==='away')||cs[1]||{};
          const nm=t=>(((t||{}).team||{}).shortDisplayName||((t||{}).team||{}).displayName||'');
          return '<div class="mrow" style="padding:6px 0;border-bottom:1px solid #12301f"><span class="small">'+esc((ev.date||'').slice(0,10))+'</span><span>'+esc(nm(home))+'</span><span class="sc" style="font-size:14px">'+((home.score!=null?home.score:'-')+' - '+(away.score!=null?away.score:'-'))+'</span><span>'+esc(nm(away))+'</span></div>';
        }).join('')+'</div>';
     }
     const rs=d.rosters||[];
     if(rs.length===2 && ((rs[0].roster||[]).length||(rs[1].roster||[]).length)){
       out+='<h2>التشكيل</h2><div class="card">'+rs.map(t=>{
         const st=(t.roster||[]).filter(p=>p.starter);
         if(!st.length) return '';
         return '<div style="margin-bottom:12px"><div class="mrow" style="justify-content:space-between;margin-bottom:6px"><b>'+esc(((t.team||{}).displayName)||'')+'</b><span class="small">'+(t.formation?esc(t.formation):'')+'</span></div>'+
          st.map(p=>'<div class="mrow" style="padding:3px 0;font-size:12px"><span class="small" style="width:24px">'+esc(p.jersey||'')+'</span><span>'+esc((((p.athlete||{}).displayName)||((p.athlete||{}).shortName)||''))+'</span><span class="small" style="margin-inline-start:auto">'+esc((((p.position||{}).abbreviation))||'')+'</span></div>').join('')+'</div>';
       }).join('')+'<div class="small">التشكيل من المصدر المجاني، وممكن يتغيّر قبل صافرة البداية.</div></div>';
     }
     box.innerHTML = out;
   }).catch(()=>{ box.innerHTML=''; });
}

function statsHTML(rows,h,a,noHead){
  return '<div class="card"'+(noHead?' style="padding:0;background:none;border:0"':'')+'>'+(noHead?'':'<div class="legd" style="margin-bottom:6px"><span>'+esc(h)+'</span><span>متوسط آخر ٥ مباريات</span><span>'+esc(a)+'</span></div>')+
   rows.map(r=>'<div class="srow"><div class="sv">'+r[0]+'</div><div class="strack"><i class="sh" style="width:'+r[2]+'%"></i><i class="sa" style="width:'+(100-r[2])+'%"></i></div><div class="sv">'+r[1]+'</div><div class="slab">'+esc(r[3])+'</div></div>').join('')+'</div>';
}

function viewNews(){
  const n = D.news||[];
  if(!n.length) return '<h1>\u0623\u062e\u0628\u0627\u0631</h1><div class="empty">\u0645\u0641\u064a\u0634 \u0623\u062e\u0628\u0627\u0631 \u0645\u0648\u062b\u0648\u0642\u0629 \u0627\u0644\u0646\u0647\u0627\u0631\u062f\u0629.</div>';
  return '<h1>\u0623\u062e\u0628\u0627\u0631</h1>'+adSlot('news-top')+'<div class="card news">'+n.map(x=>'<div class="n"><div class="ttl">'+esc(x.t)+'</div><div class="body">'+esc(x.b)+'</div><div class="src">'+esc(x.d||'')+' \u00b7 \u0627\u0644\u0645\u0635\u062f\u0631: '+esc(x.s)+'</div></div>').join('')+'</div>';
}

function viewPredictions(){
  const list = D.matches.filter(m=>m.pr && effState(m)!=='post').sort((a,b)=>b.pr.conf-a.pr.conf);
  const R = D.record || {total:0,hits:0,rate:null,pending:0,unlogged:0,last:[]};
  if(!list.length) return '<div class="empty">مفيش توقعات متاحة دلوقتي.</div>';
  const top = list.slice(0,3);
  const pickCard = (m, big) => {
    const p = m.pr, st = effState(m);
    const tag = st==='post' ? '<span class="stt">انتهت</span>' : (st==='in' ? '<span class="stt live">مباشر</span>' : '<span class="kick">'+fmt(m.kick)+'</span>');
    if(p.nodata) return '<a class="card pcard" href="#/match/'+m.id+'">'+
      '<div class="mrow"><span class="lg2">'+esc(m.lgn)+'</span>'+tag+'</div>'+
      '<div class="mrow" style="margin-top:12px"><div class="tm"><span class="bwrap">'+badge(m.hbi,m.h)+'</span><span>'+esc(m.h)+'</span></div>'+
      '<div class="mid"><div class="sc" style="font-size:15px;color:#9dbdaf">VS</div></div>'+
      '<div class="tm"><span class="bwrap">'+badge(m.abi,m.a)+'</span><span>'+esc(m.a)+'</span></div></div>'+
      '<div class="pickline"><span class="picktag">البيانات مش كافية</span></div>'+
      '<div class="why"><div>· محتاجين ٥ ماتشات على الأقل لكل فريق في جدول الدوري عشان نحسب نسبة، ومش بنحط رقم من غير أساس.</div></div>'+
      '</a>';
    return '<a class="card pcard'+(big?' pbig':'')+'" href="#/match/'+m.id+'">'+
      '<div class="mrow"><span class="lg2">'+esc(m.lgn)+'</span>'+tag+'</div>'+
      '<div class="mrow" style="margin-top:12px"><div class="tm"><span class="bwrap">'+badge(m.hbi,m.h)+'</span><span>'+esc(m.h)+'</span></div>'+
      '<div class="mid"><div class="sc" style="font-size:'+(big?'22':'18')+'px">'+esc(p.score)+'</div><div class="small" style="font-size:10px;color:#8fb3a2">النتيجة المتوقعة</div></div>'+
      '<div class="tm"><span class="bwrap">'+badge(m.abi,m.a)+'</span><span>'+esc(m.a)+'</span></div></div>'+
      '<div class="pickline"><span class="picktag">التوقع: '+esc(p.pick)+'</span><span class="confpill">احتمال '+Math.round(Math.max(p.hp,p.dp,p.ap)*100)+'%</span></div>'+
      '<div class="bar" style="margin-top:10px"><i class="b1" style="width:'+(p.hp*100).toFixed(1)+'%"></i><i class="b2" style="width:'+(p.dp*100).toFixed(1)+'%"></i><i class="b3" style="width:'+(p.ap*100).toFixed(1)+'%"></i></div>'+
      '<div class="legd"><span>'+esc(m.h)+' '+Math.round(p.hp*100)+'%</span><span>تعادل '+Math.round(p.dp*100)+'%</span><span>'+esc(m.a)+' '+Math.round(p.ap*100)+'%</span></div>'+
      '<div class="small" style="margin-top:4px;color:#8fb3a2">نسبة محسوبة من أرقام الموسم، مش ضمان.</div>'+
      ((p.why&&p.why.length)?'<div class="why">'+p.why.slice(0,big?3:2).map(w=>'<div>· '+esc(w)+'</div>').join('')+'</div>':'')+
      '</a>';
  };
  const rec = R.total
    ? '<div class="reccard"><div class="recnum">'+R.rate+'%</div><div class="reclab">نسبة إصابة التوقعات</div>'+
      '<div class="recmeta">'+R.hits+' صح من '+R.total+' مباراة خلصت'+(R.pending?' · '+R.pending+' توقع لسه معلّق':'')+'</div>'+
      (R.unlogged?'<div class="recmeta">'+R.unlogged+' ماتش خلص قبل ما التسجيل يبدأ ومش محسوب في النسبة.</div>':'')+
      (R.brier!=null?'<div class="recmeta">متوسط خطأ النسبة (Brier): '+R.brier+' — أقل يعني أدق، والصفر يعني توقعات مطابقة تمامًا.</div>':'')+
      '<div class="recchips">'+R.last.map(x=>'<span class="rchip '+(x.hit?'hit':'miss')+'">'+(x.hit?'\u2713':'\u2717')+'</span>').join('')+'</div></div>'
    : '<div class="reccard"><div class="recnum">\u2014</div><div class="reclab">السجل لسه بيبدأ</div>'+
      '<div class="recmeta">من أول ما الماتشات تخلص، كل توقع بيتسجل بنتيجته: صح أو غلط. مفيش نتيجة بنحطها من عندنا.</div>'+
      (R.pending?'<div class="recmeta">'+R.pending+' توقع مستني صافرة النهاية.</div>':'')+
      (R.unlogged?'<div class="recmeta">'+R.unlogged+' ماتش خلص قبل ما نبدأ تسجيل السجل النهاردة، فمش محسوب في النسبة — لا صح ولا غلط.</div>':'')+'</div>';
  let out = '<div class="hero"><h1>توقعات النهاردة</h1><div class="sub">توقع واحد واضح لكل مباراة، بنتيجة متوقعة وثقة صريحة وسبب من أرقام الفريقين.</div>'+
    '<div class="hstats"><div class="hst"><b>'+list.length+'</b><span>توقع النهاردة</span></div>'+
    '<div class="hst"><b>'+(R.rate!=null?R.rate+'%':'\u2014')+'</b><span>نسبة الإصابة</span></div>'+
    '<div class="hst"><b>'+(R.total||0)+'</b><span>مباراة مسجّلة</span></div></div></div>';
  out += '<div class="warn">التوقعات تحليلية مش ضمان، ومفيش أي نصيحة مالية أو مراهنات.</div>';
  out += '<div class="card"><div class="ttl">إزاي بنحسب النسبة؟</div><div class="small" style="line-height:1.9">النسبة محسوبة من أرقام الموسم: أهداف كل فريق مسجلة ومستقبلة لكل مباراة، ومتوسط أهداف الدوري، وأفضلية الأرض (المضيف ×١.٣٣ والضيف ×١.١٠)، على توزيع بواسون، وبعدها تقليص ١٤٪ ناحية النسب العامة عشان نمنع المبالغة. المجموع دايمًا ١٠٠٪. النسبة تقدير محسوب، مش ضمان، ومفيش رقم من غير بيانات.</div></div>';
  out += rec;
  out += '<h2>أعلى ثقة</h2><div class="grid g1">'+top.map(m=>pickCard(m,true)).join('')+'</div>';
  out += adSlot('predictions-mid');
  out += '<h2>كل التوقعات</h2><div class="grid g1">'+list.map(m=>pickCard(m,false)).join('')+'</div>';
  out += '<a class="cta archlink" href="#/archive">أرشيف التوقعات والنتائج — كل توقع خلص بنتيجته ›</a>';
  return out;
}

function norm(s){return (s||'').replace(/[أإآ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').replace(/\s+/g,' ').trim().toLowerCase();}
function findTeam(q){
  const nq = norm(q);
  const hits = [];
  D.matches.forEach(m=>{
    if(norm(m.h).includes(nq)||norm(m.a).includes(nq)) hits.push(m);
  });
  if(hits.length) return hits;
  // league name search
  return D.matches.filter(m=>norm(m.lgn).includes(nq));
}
function answer(q){
  const nq = norm(q);
  if(!nq) return 'اكتب اسم فريق أو مباراة، وأنا أقولك التوقع والأرقام.';
  // league table question
  const lg = D.leagues.find(l=>norm(l.name).includes(nq));
  if(lg && D.tables[lg.slug] && /ترتيب|جدول/.test(nq)){
    const r = D.tables[lg.slug].slice(0,6).map((x,i)=>(i+1)+'. '+x.n+' - '+(x.pts|0)+' نقطة').join('\n');
    return 'ترتيب '+lg.name+':\n'+r;
  }
  const ms = findTeam(q);
  if(!ms.length) return 'مفيش مباراة بالاسم ده في البيانات الحالية. جرّب اسم الفريق بس، زي: براغا أو الهلال.';
  const m = ms[0], p = m.pr;
  if(!p) return esc(m.h)+' × '+esc(m.a)+' — '+fmt(m.kick)+'، مفيش توقع محسوب للمباراة دي.';
  let out = '**'+m.h+' × '+m.a+'** ('+m.lgn+')\n';
  out += (m.st==='pre' ? 'المباراة: '+fmt(m.kick)+' بتوقيت القاهرة' : (m.st==='in' ? 'مباشر: '+m.dt+' ('+(m.hs??0)+'-'+(m.as??0)+')' : 'انتهت: '+(m.hs??0)+'-'+(m.as??0)));
  out += '\nالتوقع: '+p.pick+' — النتيجة المتوقعة '+p.score+' بثقة '+p.conf+'%\n';
  out += 'الاحتمالات: '+m.h+' '+Math.round(p.hp*100)+'% · تعادل '+Math.round(p.dp*100)+'% · '+m.a+' '+Math.round(p.ap*100)+'%';
  if(p.chips) out += '\nالركنيات المتوقعة: '+p.chips[0]+' مقابل '+p.chips[1]+' · الكروت: '+p.chips[2]+' مقابل '+p.chips[3];
  if(p.stats) out += '\nعندنا إحصائيات كاملة للفريقين في صفحة المباراة.';
  out += '\n(توقع تحليلي مش ضمان.)';
  if(ms.length>1) out += '\nفي '+ms.length+' مباريات بالاسم ده، أولها معروض.';
  return out;
}
function viewAsk(){
  return '<h1>المساعد</h1><div class="card"><input id="q" class="qin" placeholder="اسأل عن أي مباراة أو فريق… مثال: براغا"><div id="ans" class="ans">اكتب اسم الفريق وسيب الباقي عليّا.</div></div>'+
  '<div class="grid g3 lgrid" style="margin-top:12px">'+D.matches.filter(m=>m.pr).slice(0,8).map(m=>'<a class="card" href="#/match/'+m.id+'"><span class="nm">'+esc(m.h)+' × '+esc(m.a)+'</span><span class="pill">'+m.pr.conf+'%</span></a>').join('')+'</div>';
}
function bindAsk(){
  const inp = document.getElementById('q'); if(!inp) return;
  const qs = (location.hash.split('?')[1]||'');
  const pre = qs ? decodeURIComponent(qs.replace(/^q=/,'')) : '';
  const run = ()=>{ document.getElementById('ans').textContent = answer(inp.value).replace(/\*\*/g,''); };
  inp.addEventListener('input', ()=>{ if(inp.value.trim().length>2) run(); });
  inp.addEventListener('keydown', e=>{ if(e.key==='Enter') run(); });
  if(pre){ inp.value = pre; run(); }
}


const BUILT = new Date(D.built_ts || Date.now());
function minsOld(){ return Math.round((Date.now()-BUILT.getTime())/60000); }
function clientToday(){
  return new Date().toLocaleDateString('en-CA',{timeZone:'Africa/Cairo'});
}
function stamp(){
  const el = document.getElementById('stamp'); if(!el) return;
  const staleDay = clientToday() !== D.today;
  const old = document.getElementById('stalebar');
  if(staleDay && !old){
    const b = document.createElement('div');
    b.id = 'stalebar'; b.className = 'stalebar';
    b.textContent = 'البيانات المعروضة بتاريخ '+D.today+' — الموقع بيتحدّث تلقائيًا، وده آخر تحديث متاح.';
    el.parentNode.insertBefore(b, el.nextSibling);
  }
  if(!staleDay && old) old.remove();
  const m = minsOld();
  el.textContent = 'آخر تحديث للبيانات: '+D.built+(m>=60?(' · قبل '+Math.round(m/60)+' ساعة'):(m>0?(' · قبل '+m+' دقيقة'):''));
  el.classList.toggle('old', m>45);
}
function setState(card, txt, live){
  const st = card.querySelector('.stt'); if(!st) return;
  st.textContent = txt; st.classList.toggle('live', !!live);
}
function applyScore(m, sc, state, detail){
  document.querySelectorAll('.card[data-ev="'+m.id+'"]').forEach(card=>{
    const scEl = card.querySelector('.sc');
    if(scEl && sc[0]!=null && sc[1]!=null) scEl.textContent = sc[0]+' - '+sc[1];
    if(state==='post') setState(card, 'انتهت', false);
    else if(state==='in') setState(card, detail||'مباشر', true);
    else setState(card, detail||'لم تبدأ', false);
  });
}
let LIVE = {};
function mergeOne(ev, lg){
  const comp=(ev.competitions||[])[0]||{};
  const stt=((ev.status||{}).type)||{};
  const sc=[null,null]; let home=null, away=null;
  (comp.competitors||[]).forEach(c=>{
    const nm=(c.team||{}).displayName||(c.team||{}).name||'';
    const logo=((c.team||{}).logo)||'';
    if(c.homeAway==='home'){sc[0]=c.score;home={n:nm,l:logo,id:c.id};} else {sc[1]=c.score;away={n:nm,l:logo,id:c.id};}
  });
  LIVE[String(ev.id)]={lg:lg, state:stt.state||'', detail:stt.shortDetail||stt.detail||'',
    hs:sc[0], as:sc[1], kick:ev.date||'', home:home, away:away};
}
function applyLive(){
  let changed=false;
  D.matches.forEach(m=>{
    const L=LIVE[String(m.id)]; if(!L) return;
    if(m.st!==L.state || String(m.hs)!==String(L.hs) || String(m.as)!==String(L.as) || m.dt!==L.detail){
      m.st=L.state; m.hs=L.hs; m.as=L.as; m.dt=L.detail; changed=true;
    }
  });
  // مباريات جديدة ظهرت بعد بناء الصفحة
  Object.keys(LIVE).forEach(id=>{
    if(D.matches.some(m=>String(m.id)===id)) return;
    const L=LIVE[id];
    if(!L.home||!L.away) return;
    D.matches.push({id:id, lg:L.lg, lgn:lgName(L.lg), h:L.home.n, a:L.away.n,
      hid:String(L.home.id||''), aid:String(L.away.id||''), hl:L.home.l, al:L.away.l,
      hs:L.hs, as:L.as, st:L.state, dt:L.detail, kick:L.kick});
    changed=true;
  });
  return changed;
}
function fetchLive(){
  const today = D.today;
  const lgs = {};
  D.matches.forEach(m=>{ if(dkey(m.kick)===today) lgs[m.lg]=1; });
  ['eng.1','esp.1','ita.1','ger.1','fra.1','ksa.1','por.1','tur.1','uefa.champions','egy'].forEach(l=>lgs[l]=1);
  const keys = Object.keys(lgs);
  let done = 0;
  keys.forEach(lg=>{
    fetch('https://site.web.api.espn.com/apis/site/v2/sports/soccer/'+lg+'/scoreboard?dates='+today.replace(/-/g,''))
      .then(r=>r.json())
      .then(d=>{ (d.events||[]).forEach(ev=>mergeOne(ev, lg)); })
      .catch(()=>{})
      .finally(()=>{
        done++;
        if(done===keys.length){
          const changed = applyLive();
          stamp();
          if(changed) route();
        }
      });
  });
}

const LINE=[['حُرّاس المرمى',['G','GK','GK-L','GK-R']],['خط الدفاع',['D','DEF','CD','CD-L','CD-R','CB','LB','RB','LWB','RWB']],
 ['خط الوسط',['M','MID','DM','CDM','CM','CM-L','CM-R','AM','AM-L','AM-R','LM','RM']],['خط الهجوم',['F','FWD','CF','ST','S','LW','RW','A']]];
function squadExtra(){
  const box=document.getElementById('squad'); if(!box) return;
  const slug=box.getAttribute('data-slug'), id=box.getAttribute('data-id');
  if(!slug||!id) return;
  fetch('https://site.web.api.espn.com/apis/site/v2/sports/soccer/'+slug+'/teams/'+id+'/roster')
   .then(r=>r.json()).then(d=>{
     const ath=(d.athletes||[]).filter(a=>a&&(a.displayName||a.fullName));
     if(!ath.length){ box.innerHTML=''; return; }
     const groups=LINE.map(g=>[g[0], ath.filter(a=>g[1].indexOf(((a.position||{}).abbreviation)||'')>=0)]).filter(g=>g[1].length);
     const seen={}; groups.forEach(g=>g[1].forEach(a=>{seen[a.id]=1;}));
     const rest=ath.filter(a=>!seen[a.id]);
     if(rest.length) groups.push(['بقية اللاعبين', rest]);
     let out='<h2>قائمة الفريق</h2><div class="card" style="padding:8px 12px">';
     groups.forEach(g=>{
       out+='<div class="small" style="color:#f0c869;font-weight:700;padding:8px 0 4px">'+esc(g[0])+'</div>';
       out+=g[1].map(a=>'<div class="mrow" style="padding:4px 0;border-bottom:1px solid #12301f"><span class="small" style="width:26px">'+esc(a.jersey||'')+'</span><span>'+esc(a.displayName||a.fullName)+'</span><span class="small" style="margin-inline-start:auto">'+esc(posName(((a.position||{}).abbreviation)||''))+(a.age?' · '+a.age+' سنة':'')+'</span></div>').join('');
     });
     out+='</div>';
     box.innerHTML=out;
   }).catch(()=>{ box.innerHTML=''; });
}

function teamExtra(){
  const box = document.getElementById('teamextra'); if(!box) return;
  const slug = box.getAttribute('data-slug'), id = box.getAttribute('data-id');
  if(!slug||!id){ box.innerHTML=''; return; }
  fetch('https://site.web.api.espn.com/apis/site/v2/sports/soccer/'+slug+'/teams/'+id+'/schedule')
    .then(r=>r.json()).then(d=>{
      const evs=(d.events||[]).map(ev=>{
        const c=(ev.competitions||[])[0]||{};
        const stt=((ev.status||{}).type)||{};
        const me=(c.competitors||[]).find(x=>String((x.team||{}).id)===String(id))||{};
        const opp=(c.competitors||[]).find(x=>String((x.team||{}).id)!==String(id))||{};
        return {date:ev.date, state:stt.state||'', detail:stt.shortDetail||'',
          home:me.homeAway==='home', my:(me.score!=null?me.score:null), op:(opp.score!=null?opp.score:null),
          oppName:((opp.team||{}).displayName||(opp.team||{}).name||''),
          win:(me.winner===true), draw:(me.winner===false&&opp.winner===false)};
      }).filter(x=>x.date);
      evs.sort((a,b)=>new Date(a.date)-new Date(b.date));
      const done = evs.filter(x=>x.state==='post').slice(-6).reverse();
      const next = evs.filter(x=>x.state==='pre').slice(0,4);
      let out='';
      if(done.length){
        out += '<h2>آخر النتائج</h2><div class="card" style="padding:6px 10px">'+done.map(x=>{
          const res = x.win?'<span style="color:#7fe3b4">فوز</span>':(x.draw?'<span style="color:#f0c869">تعادل</span>':'<span style="color:#ff8fa3">خسارة</span>');
          return '<div class="mrow" style="padding:7px 0;border-bottom:1px solid #12301f"><span class="small">'+x.date.slice(0,10)+'</span><span>'+esc(x.oppName)+' '+(x.home?'(أرضنا)':'(خارج)')+'</span><span class="sc" style="font-size:14px">'+(x.my??'-')+' - '+(x.op??'-')+'</span><span>'+res+'</span></div>';
        }).join('')+'</div>';
      }
      if(next.length){
        out += '<h2>المباريات القادمة</h2><div class="card" style="padding:6px 10px">'+next.map(x=>
          '<div class="mrow" style="padding:7px 0;border-bottom:1px solid #12301f"><span class="small">'+x.date.slice(0,10)+'</span><span>'+esc(x.oppName)+' '+(x.home?'(أرضنا)':'(خارج)')+'</span><span class="kick">'+fmt(x.date)+'</span></div>').join('')+'</div>';
      }
      box.innerHTML = out || '<div class="empty">مفيش بيانات إضافية للفريق.</div>';
    }).catch(()=>{ box.innerHTML='<div class="empty">مش قادرين نجيب بيانات الفريق دلوقتي.</div>'; });
}

window.__mt = {get D(){return D;}, get LIVE(){return LIVE;}, fetchLive:function(){fetchLive();}, route:function(){route();}};
function startLive(){
  stamp();
  fetchLive();
  tickKick();
  setInterval(()=>{ stamp(); fetchLive(); }, 60000);
  setInterval(tickKick, 1000);
}

const ADS = __ADSJSON__;
function placeAds(){
  const slots=[...document.querySelectorAll('#app .adslot')];
  slots.forEach((sl,i)=>{
    const html = (i===0) ? (ADS.top||ADS.mid||'') : (ADS.bottom||'');
    if(!html || sl.dataset.filled) return;
    sl.dataset.filled='1';
    sl.innerHTML='';
    try{ sl.appendChild(document.createRange().createContextualFragment(html)); }catch(e){}
  });
}
function route(){
  const seeded = document.body.getAttribute('data-route') || '';
  const raw = seeded || location.hash.replace(/^#/,'') || '/';
  const h = raw.split('?')[0];
  const parts = h.split('/').filter(Boolean);
  let out;
  if(!parts.length) out = viewHome();
  else if(parts[0]==='leagues') out = viewLeagues();
  else if(parts[0]==='league') out = viewLeague(parts[1]);
  else if(parts[0]==='team') out = viewTeam(parts[1],parts[2]);
  else if(parts[0]==='match') out = viewMatch(parts[1]);
  else if(parts[0]==='archive') out = viewArchive(parts[1]);
  else if(parts[0]==='news') out = viewNews();
  else if(parts[0]==='predictions') out = viewPredictions();
  else if(parts[0]==='ask') out = viewAsk();
  else out = viewHome();
  document.getElementById('app').innerHTML = out;
  document.querySelectorAll('.nav a').forEach(a=>a.classList.toggle('on', a.getAttribute('href')==='#'+h));
  window.scrollTo(0,0);
  if(parts[0]==='ask') bindAsk();
  startLive();
  if(parts[0]==='team'){ teamExtra(); squadExtra(); }
  if(parts[0]==='match') matchExtra();
  const seo=document.getElementById('seo'); if(seo) seo.remove();
  placeAds();
}
window.addEventListener('hashchange',route);
route();
"""

def render(data, news=None, route=None, seo=None, ads=None):
    badge_uri = ""
    try:
        badge_uri = open("badges_b64.txt", encoding="utf-8").read().strip()
    except Exception:
        badge_uri = ""
    data = dict(data)
    data["news"] = news or []
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    nav = [("#/", "الرئيسية"), ("#/leagues", "الدوريات"), ("#/news", "أخبار"), ("#/predictions", "التوقعات"), ("#/archive", "الأرشيف"), ("#/ask", "المساعد")]
    navhtml = "".join('<a href="%s">%s</a>' % (u, t) for u, t in nav)
    seo = seo or {}
    page_title = seo.get("title") or ("%s · مباريات ونتائج وجداول" % SITE_NAME)
    page_desc = seo.get("desc") or "مباريات اليوم ونتائج وجداول الدوريات الكبرى، توقعات تحليلية لكل مباراة، وأخبار الكورة بتوقيت القاهرة."
    canon = "https://tips.zmenu.us.ci" + (seo.get("path") or "/")
    seo_html = ""
    if seo.get("body"):
        seo_html = '<div id="seo" class="seo"><h1>%s</h1>%s</div>' % (seo.get("h1", ""), seo["body"])
    route_attr = route or ""
    ads = ads or {}
    ad_top = (ads.get("top") or "") + (ads.get("bottom") or "") + (ads.get("mid") or "")
    js_ads = json.dumps({"top": ads.get("top") or "", "mid": ads.get("mid") or "", "bottom": ads.get("bottom") or ""}, ensure_ascii=False).replace("</", "<\\/")
    body_cls = "ads" if ads else ""
    return """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<meta property="og:type" content="website"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s">
<meta name="robots" content="index,follow">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;800;900&display=swap" rel="stylesheet">
<style>%s</style></head><body class="%s" data-route="%s">
<div class="top"><div class="topin"><div class="brand">%s</div><nav class="nav">%s</nav></div></div>
<div class="wrap"><div id="stamp" class="stamp">آخر تحديث: %s</div>%s<main id="app"></main>
<footer>بيانات من ESPN و365Scores · بتوقيت القاهرة · التوقعات تحليلية مش ضمان<br><a href="/about/">عن الموقع</a> · <a href="/privacy/">سياسة الخصوصية</a> · <a href="/disclaimer/">التوقعات مش ضمان</a><br>آخر تحديث: %s</footer><a class="askbtn" href="#/ask">اسأل المساعد</a></div>
<script id="site-data" type="application/json">%s</script>
<div id="adhold" style="position:fixed;left:-9999px;top:0;width:1px;height:1px;overflow:hidden">%s</div>
<script>%s</script></body></html>""" % (page_title, page_desc, canon, page_title, page_desc, canon, CSS.replace("@BADGES@", badge_uri), body_cls, route_attr, SITE_NAME_HTML, navhtml, data.get("built", ""), seo_html, data.get("built", ""), payload, ad_top, JS.replace("__ADSJSON__", js_ads))
