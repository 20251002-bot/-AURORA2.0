html_content = """<!DOCTYPE html>
<html lang="zh-HK">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AURORA 極光音響｜讓每個音符精準觸動心弦</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{
  --bg:#07070f;--bg2:#0d0d1a;--card:#12121f;
  --c1:#00e5c0;--c2:#7b5cff;--c3:#ff5c8a;
  --txt:#e8e8f0;--dim:#9a9ab0;
}
html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--txt);font-family:"PingFang TC","Microsoft JhengHei",-apple-system,sans-serif;line-height:1.7;overflow-x:hidden}
a{color:inherit;text-decoration:none}
.wrap{max-width:1100px;margin:0 auto;padding:0 20px}
section{padding:80px 0;border-bottom:1px solid #1a1a2b}
h2{font-size:2rem;margin-bottom:8px;background:linear-gradient(90deg,var(--c1),var(--c2));-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{color:var(--dim);margin-bottom:40px;font-size:.95rem}
.tag{display:inline-block;font-size:.75rem;letter-spacing:2px;color:var(--c1);border:1px solid #233;margin:0 0 12px;padding:4px 12px;border-radius:20px}

/* NAV */
nav{position:sticky;top:0;z-index:99;background:rgba(7,7,15,.85);backdrop-filter:blur(12px);border-bottom:1px solid #1a1a2b}
nav .wrap{display:flex;align-items:center;justify-content:space-between;height:64px}
.logo{font-weight:700;letter-spacing:3px;background:linear-gradient(90deg,var(--c1),var(--c2),var(--c3));-webkit-background-clip:text;background-clip:text;color:transparent}
nav ul{display:flex;gap:22px;list-style:none;font-size:.85rem;color:var(--dim)}
nav ul a:hover{color:var(--c1)}
.btn{display:inline-block;padding:12px 28px;border-radius:30px;background:linear-gradient(90deg,var(--c1),var(--c2));color:#04040a;font-weight:700;font-size:.9rem;transition:.25s;cursor:pointer;border:none}
.btn:hover{transform:translateY(-2px);box-shadow:0 8px 30px rgba(0,229,192,.35)}
.btn.ghost{background:none;border:1px solid #2a2a40;color:var(--txt)}

/* HERO */
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:50px;align-items:center;padding:70px 0}
.hero h1{font-size:2.9rem;line-height:1.25;margin-bottom:18px}
.hero h1 span{background:linear-gradient(90deg,var(--c1),var(--c2),var(--c3));-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p{color:var(--dim);margin-bottom:24px;max-width:460px}
.hero .cta{display:flex;gap:14px;flex-wrap:wrap}
.code{margin-top:22px;font-size:.85rem;color:var(--dim)}
.code b{color:var(--c1);border:1px dashed var(--c1);padding:2px 10px;border-radius:6px;letter-spacing:1px;cursor:pointer}
.swatches{display:flex;align-items:center;gap:12px;margin-bottom:26px}
.swatches span{font-size:.85rem;color:var(--dim)}
.swatch{width:28px;height:28px;border-radius:50%;border:2px solid transparent;cursor:pointer;transition:.2s}
.swatch.active{border-color:#fff;transform:scale(1.15)}
.stage{position:relative;aspect-ratio:1;border-radius:24px;background:radial-gradient(circle at 30% 20%,#1b1b33,#0a0a14);display:flex;flex-direction:column;align-items:center;justify-content:center;overflow:hidden;border:1px solid #1e1e30}
.orb{width:58%;aspect-ratio:1;border-radius:50%;background:conic-gradient(from 0deg,var(--c1),var(--c2),var(--c3),var(--c1));filter:blur(45px);opacity:.55;animation:spin 14s linear infinite;transition:background .5s}
@keyframes spin{to{transform:rotate(360deg)}}
.ring{position:absolute;inset:12%;border:1px solid rgba(255,255,255,.08);border-radius:50%;animation:pulse 4s ease-in-out infinite}
.ring:nth-child(3){inset:24%;animation-delay:1.3s}
.stage-label{position:absolute;bottom:20px;font-size:.8rem;letter-spacing:2px;color:var(--dim);background:rgba(7,7,15,.6);padding:6px 14px;border-radius:20px;border:1px solid #232338}
@keyframes pulse{0%,100%{transform:scale(1);opacity:.5}50%{transform:scale(1.06);opacity:1}}

/* GRID CARDS */
.grid{display:grid;gap:20px}
.g3{grid-template-columns:repeat(3,1fr)}
.g4{grid-template-columns:repeat(4,1fr)}
.g2{grid-template-columns:repeat(2,1fr)}
.card{background:var(--card);border:1px solid #1e1e30;border-radius:18px;padding:26px;transition:.25s}
.card:hover{transform:translateY(-5px);border-color:#2f2f4d}
.card .ico{font-size:1.8rem;margin-bottom:14px}
.card h3{font-size:1.05rem;margin-bottom:8px}
.card p{font-size:.87rem;color:var(--dim)}

/* SPEC BAR */
.specs{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;text-align:center}
.specs div{background:var(--bg2);border:1px solid #1e1e30;border-radius:16px;padding:22px 10px}
.specs b{display:block;font-size:1.7rem;background:linear-gradient(90deg,var(--c1),var(--c2));-webkit-background-clip:text;background-clip:text;color:transparent}
.specs small{color:var(--dim);font-size:.78rem}

/* TABLE */
table{width:100%;border-collapse:collapse;font-size:.9rem}
th,td{padding:14px 12px;text-align:left;border-bottom:1px solid #1e1e30}
th{color:var(--c1);font-weight:600;font-size:.82rem;letter-spacing:1px}
td:last-child{color:var(--dim)}
tr:hover td{background:#12121f}
.hl{color:var(--c1);font-weight:700}

/* STORY */
.story{display:grid;grid-template-columns:1fr 1fr;gap:50px;align-items:center}
.story blockquote{border-left:3px solid var(--c1);padding-left:22px;font-size:1.15rem;line-height:1.9;color:#cfcfe0}
.timeline{margin-top:26px;display:grid;gap:14px}
.timeline div{display:flex;gap:14px;font-size:.88rem;color:var(--dim)}
.timeline b{color:var(--c1);min-width:52px}

/* FAQ */
details{background:var(--card);border:1px solid #1e1e30;border-radius:14px;padding:18px 22px;margin-bottom:12px}
summary{cursor:pointer;font-weight:600;font-size:.95rem;list-style:none}
summary::before{content:"＋ ";color:var(--c1)}
details[open] summary::before{content:"－ "}
details p{margin-top:12px;color:var(--dim);font-size:.88rem}

/* SCRIPT */
.step{display:flex;gap:18px;margin-bottom:18px;background:var(--card);border:1px solid #1e1e30;border-radius:16px;padding:18px 22px}
.step .n{min-width:38px;height:38px;border-radius:50%;background:linear-gradient(135deg,var(--c1),var(--c2));color:#04040a;font-weight:700;display:flex;align-items:center;justify-content:center}
.step h4{font-size:.98rem;margin-bottom:4px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.step p{font-size:.88rem;color:var(--dim)}
.step .t{font-size:.75rem;color:var(--c3);letter-spacing:1px;border:1px solid rgba(255,92,138,.3);padding:1px 8px;border-radius:10px}

/* CTA & WARRANTY */
.warranty{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:34px auto;max-width:780px}
.warranty div{background:rgba(255,255,255,.03);border:1px solid #23233a;border-radius:14px;padding:16px}
.warranty b{display:block;color:var(--c1);font-size:.95rem;margin-bottom:4px}
.warranty span{font-size:.8rem;color:var(--dim)}
.timer{display:inline-flex;gap:12px;margin:18px 0 28px;background:#07070f;padding:12px 24px;border-radius:16px;border:1px solid #23233a}
.timer div{text-align:center;min-width:48px}
.timer b{display:block;font-size:1.5rem;color:var(--c3)}
.timer small{font-size:.7rem;color:var(--dim)}
.final{text-align:center;background:linear-gradient(135deg,#12121f,#0d0d1a);border-radius:26px;padding:60px 30px;border:1px solid #23233a}
.final h2{font-size:2.2rem}
footer{padding:40px 0;text-align:center;color:#5a5a72;font-size:.8rem}

/* TOAST */
.toast{position:fixed;bottom:24px;right:24px;background:var(--c1);color:#04040a;font-weight:700;padding:12px 22px;border-radius:12px;box-shadow:0 10px 30px rgba(0,229,192,.3);opacity:0;pointer-events:none;transition:.3s;z-index:999}
.toast.show{opacity:1;transform:translateY(-6px)}

@media(max-width:860px){
  .hero,.story{grid-template-columns:1fr}
  .g3,.g4,.warranty{grid-template-columns:1fr 1fr}
  .specs{grid-template-columns:1fr 1fr}
  .hero h1{font-size:2.1rem}
  nav ul{display:none}
}
@media(max-width:520px){.g3,.g4,.g2,.warranty{grid-template-columns:1fr}}
</style>
</head>
<body>

<nav><div class="wrap">
  <div class="logo">AURORA</div>
  <ul>
    <li><a href="#story">品牌故事</a></li>
    <li><a href="#feature">核心亮點</a></li>
    <li><a href="#tech">技術規格</a></li>
    <li><a href="#scene">使用場景</a></li>
    <li><a href="#compare">產品對比</a></li>
    <li><a href="#faq">常見問題</a></li>
    <li><a href="#script">3分鐘講稿</a></li>
  </ul>
  <a class="btn" href="#buy">立即選購</a>
</div></nav>

<!-- 1. HERO -->
<section id="top" style="border:none"><div class="wrap hero">
  <div>
    <span class="tag">2026 全新旗艦</span>
    <h1>AURORA 極光音響<br><span>讓每個音符精準觸動心弦</span></h1>
    <p>360° 環繞聲場 × 混合式主動降噪 × 36 小時超長續航。唔止係一隻耳機，而係一個可以隨時切換嘅私人聲音空間。</p>
    <div class="swatches">
      <span>選擇配色：</span>
      <button class="swatch active" style="background:linear-gradient(135deg,#00e5c0,#7b5cff)" onclick="setTheme('#00e5c0','#7b5cff','#ff5c8a','極光漸層 · Aurora Green',this)" title="極光漸層"></button>
      <button class="swatch" style="background:linear-gradient(135deg,#4f8cff,#1e293b)" onclick="setTheme('#4f8cff','#64748b','#38bdf8','午夜星曜 · Midnight Black',this)" title="午夜星曜"></button>
      <button class="swatch" style="background:linear-gradient(135deg,#e2e8f0,#94a3b8)" onclick="setTheme('#e2e8f0','#94a3b8','#38bdf8','冰川流銀 · Glacier Silver',this)" title="冰川流銀"></button>
      <span id="colorName" style="color:var(--c1);font-weight:600">極光漸層 · Aurora Green</span>
    </div>
    <div class="cta">
      <a class="btn" href="#buy">立即選購 HK$899</a>
      <a class="btn ghost" href="#feature">睇產品亮點</a>
    </div>
    <div class="code">限時 88 折優惠碼（點擊複製）：<b onclick="copyCode('AURORA88')">AURORA88</b></div>
  </div>
  <div class="stage">
    <div class="orb"></div><div class="ring"></div><div class="ring"></div>
    <div class="stage-label" id="stageLabel">AURORA PRO · 360° SPATIAL</div>
  </div>
</div></section>

<!-- 2. 品牌故事 -->
<section id="story"><div class="wrap">
  <span class="tag">01 · BRAND STORY</span>
  <h2>品牌故事</h2>
  <p class="sub">點解會有 AURORA 極光音響</p>
  <div class="story">
    <blockquote>「我哋發現都市人每日平均戴耳機超過 4 小時，但好少人真正享受過一段完全安靜嘅時間。AURORA 想做嘅，係畀你隨時可以關上世界嘅門，進入屬於自己嘅私人聲音空間。」</blockquote>
    <div class="timeline">
      <div><b>2023</b><span>團隊成立，專注聲學算法與空間音訊研發</span></div>
      <div><b>2024</b><span>第一代雙饋式混合主動降噪技術定型</span></div>
      <div><b>2025</b><span>360° 環繞聲場專利通過聲學實驗室測試</span></div>
      <div><b>2026</b><span>AURORA 極光音響旗艦版正式推出</span></div>
    </div>
  </div>
</div></section>

<!-- 3. 三大亮點 -->
<section id="feature"><div class="wrap">
  <span class="tag">02 · HIGHLIGHTS</span>
  <h2>三大核心亮點</h2>
  <p class="sub">三個理由，令你一聽就回唔到頭</p>
  <div class="grid g3">
    <div class="card"><div class="ico">🌀</div><h3>360° 環繞聲場</h3><p>專利聲學腔體配合雙單體對稱設計，聲音唔再係由左右兩邊入嚟，而係包圍你整個頭部，聽現場錄音有種坐咗喺舞台中間嘅感覺。</p></div>
    <div class="card"><div class="ico">🔇</div><h3>-42dB 混合式降噪</h3><p>前饋＋反饋雙麥克風架構，每秒採樣 48,000 次環境噪音。地鐵、機艙、辦公室嘅低頻恆定噪音，一戴就消失。</p></div>
    <div class="card"><div class="ico">🔋</div><h3>36 小時超長續航</h3><p>耳機本身 9 小時，連充電盒總共 36 小時。出差一星期唔使帶充電線。快充 10 分鐘可以聽 3 小時。</p></div>
  </div>
</div></section>

<!-- 4. 規格快覽 -->
<section id="tech"><div class="wrap">
  <span class="tag">03 · SPECIFICATIONS</span>
  <h2>技術規格拆解</h2>
  <p class="sub">用硬實力說話嘅聲學架構</p>
  <div class="specs" style="margin-bottom:36px">
    <div><b>360°</b><small>環繞聲場</small></div>
    <div><b>36h</b><small>總續航</small></div>
    <div><b>10min</b><small>快充 = 3 小時</small></div>
    <div><b>-42dB</b><small>降噪深度</small></div>
  </div>
  <div class="grid g2">
    <div class="card"><h3>聲學單體</h3><p>10mm 鈦鍍膜動圈單體<br>頻率響應 20Hz–40kHz<br>支援 LDAC / AAC / SBC 高清編碼</p></div>
    <div class="card"><h3>無線連接</h3><p>藍牙 5.3 旗艦晶片<br>遊戲模式延遲低至 38ms<br>支援雙設備無縫切換連線</p></div>
    <div class="card"><h3>高清通話</h3><p>6 麥克風波束成形陣列<br>AI 人聲分離降噪算法<br>抗風噪物理導流結構</p></div>
    <div class="card"><h3>人體工學工藝</h3><p>IPX5 級別防水防汗<br>單耳僅重 4.7g 無感佩戴<br>附送記憶海綿耳塞（S/M/L 三碼）</p></div>
  </div>
</div></section>

<!-- 5. 使用場景 -->
<section id="scene"><div class="wrap">
  <span class="tag">04 · USE CASES</span>
  <h2>四個使用場景</h2>
  <p class="sub">一日 24 小時，邊個時刻都用得着</p>
  <div class="grid g4">
    <div class="card"><div class="ico">🏠</div><h3>居家</h3><p>煲劇、打機、遠距會議。360° 聲場令電影對白同背景音效分得清清楚楚。</p></div>
    <div class="card"><div class="ico">🚇</div><h3>通勤</h3><p>地鐵低頻轟鳴係降噪最強對手，-42dB 深度可以將車廂噪音壓到幾乎聽唔到。</p></div>
    <div class="card"><div class="ico">💼</div><h3>辦公</h3><p>開放式辦公室最難集中。開降噪＋通透模式一鍵切換，會議通話唔使除耳機。</p></div>
    <div class="card"><div class="ico">🏃</div><h3>運動</h3><p>IPX5 防汗防水，4.7g 輕量設計跑跳唔會甩。記憶海綿貼合耳道，長跑都唔會痛。</p></div>
  </div>
</div></section>

<!-- 6. 對比表 -->
<section id="compare"><div class="wrap">
  <span class="tag">05 · COMPARISON</span>
  <h2>同市面產品比較</h2>
  <p class="sub">同樣預算，規格差幾遠</p>
  <table>
    <tr><th>項目</th><th>AURORA 極光</th><th>一般旗艦款</th><th>入門款</th></tr>
    <tr><td>續航（含充電盒）</td><td class="hl">36 小時</td><td>24–30 小時</td><td>15–20 小時</td></tr>
    <tr><td>降噪深度</td><td class="hl">-42dB</td><td>-35dB</td><td>-25dB</td></tr>
    <tr><td>聲場</td><td class="hl">360° 環繞</td><td>立體聲</td><td>立體聲</td></tr>
    <tr><td>快充</td><td class="hl">10 分鐘 / 3 小時</td><td>10 分鐘 / 1 小時</td><td>冇</td></tr>
    <tr><td>編碼支援</td><td class="hl">LDAC 高清</td><td>AAC</td><td>SBC</td></tr>
    <tr><td>防水</td><td class="hl">IPX5</td><td>IPX4</td><td>冇</td></tr>
    <tr><td>售價</td><td class="hl">HK$899</td><td>HK$1,500+</td><td>HK$300–500</td></tr>
  </table>
</div></section>

<!-- 7. FAQ -->
<section id="faq"><div class="wrap">
  <span class="tag">06 · FAQ</span>
  <h2>常見問題</h2>
  <p class="sub">你問得最多嘅五個問題</p>
  <details open><summary>折扣碼 AURORA88 點用？</summary><p>加入購物車後，於結帳頁面「優惠碼」欄位輸入 AURORA88，系統會自動扣除 12%，即係 88 折（折後 HK$791）。優惠碼可與新會員免運費疊加使用。</p></details>
  <details><summary>36 小時續航係點計？</summary><p>耳機單次滿電可連續播放 9 小時（開降噪 7 小時），充電盒可額外提供 3 次完整充電，合計約 36 小時。實際時間會因音量同功能使用而略有差異。</p></details>
  <details><summary>混合式降噪係咩原理？</summary><p>每隻耳機有 3 支麥克風：前饋麥克風喺耳機外側預先偵測環境噪音，反饋麥克風喺耳道內偵測漏入嘅殘餘噪音，兩組數據同步運算，可以同時處理低頻恆定噪音同中高頻突發聲。</p></details>
  <details><summary>戴得耐會唔會耳痛？</summary><p>單耳只有 4.7g，並附送 S/M/L 三碼記憶海綿耳塞。記憶海綿會隨體溫軟化貼合耳道，壓力分佈均勻，連續戴 3–4 小時一般唔會有明顯不適。</p></details>
  <details><summary>保養同退換點安排？</summary><p>所有官方渠道購買嘅 AURORA 耳機均享有 30 日無理由退換貨保障，以及 12 個月原廠一換一保養服務，並提供終身線上技術支援。</p></details>
</div></section>

<!-- 8. 3 分鐘講解指南 -->
<section id="script"><div class="wrap">
  <span class="tag">07 · 3-MIN PITCH GUIDE</span>
  <h2>3 分鐘演示逐字講稿</h2>
  <p class="sub">對齊上方頁面區塊，一邊碌網頁一邊講，啱啱好 3 分鐘</p>
  <div class="step"><div class="n">1</div><div><h4>品牌故事 <span class="t">約 25 秒 · 對應區塊 01</span></h4><p>「大家好，今日想介紹『AURORA 極光音響』。我哋研發呢款耳機嘅初衷好簡單：都市人每日平均戴耳機超過 4 個鐘，但好少人真正享受過一段安靜嘅時間。我哋想做嘅唔止係一對耳機，而係一個隨時可以一鍵切換嘅私人聲音空間。」</p></div></div>
  <div class="step"><div class="n">2</div><div><h4>產品視覺與配色 <span class="t">約 20 秒 · 對應頂部 Hero 區</span></h4><p>「大家睇下佢嘅外觀設計，靈感嚟自北極光嘅流動漸層。我哋提供咗極光漸層、午夜星曜同冰川流銀三種配色（現場點擊切換色圓），霧面親膚質感，既有科技感又唔易留指紋。」</p></div></div>
  <div class="step"><div class="n">3</div><div><h4>三大核心亮點 <span class="t">約 40 秒 · 對應區塊 02</span></h4><p>「AURORA 專注做好三件事：第一，360° 空間環繞聲場，聽歌睇戲有置身現場嘅包圍感；第二，-42dB 混合主動降噪，一秒隔絕外界嘈雜；第三，36 小時超長續航，成個禮拜通勤都唔使日日充電。」</p></div></div>
  <div class="step"><div class="n">4</div><div><h4>技術規格拆解 <span class="t">約 35 秒 · 對應區塊 03</span></h4><p>「點解做到咁高水準？內部用咗 10mm 鈦鍍膜動圈單體，高音通透、低音飽滿；配備 6 麥克風陣列同藍牙 5.3，支援 LDAC 高清傳輸，開埋遊戲模式延遲低至 38 毫秒，打機睇片聲畫同步。」</p></div></div>
  <div class="step"><div class="n">5</div><div><h4>四大使用場景 <span class="t">約 30 秒 · 對應區塊 04</span></h4><p>「無論邊類用家都啱用：喺屋企煲劇開 Zoom 人聲清晰；搭地鐵通勤一開降噪即刻靜晒；喺辦公室做嘢更專注；落街跑步做運動，IPX5 防水防汗加 4.7g 輕量化完全唔易甩。」</p></div></div>
  <div class="step"><div class="n">6</div><div><h4>同市面產品比較 <span class="t">約 20 秒 · 對應區塊 05</span></h4><p>「直接同市面同價位耳機比較：一般款得 20 幾個鐘續航、-30dB 降噪；AURORA 俾到 36 小時續航、-42dB 深度降噪，仲支援充電 10 分鐘聽足 3 個鐘嘅快充，性價比非常突出。」</p></div></div>
  <div class="step"><div class="n">7</div><div><h4>常見問題、售後與促單 <span class="t">約 30 秒 · 對應區塊 06 &amp; 底部結帳</span></h4><p>「買得放心最緊要，我哋提供 12 個月原廠保養、30 日無理由退換同終身技術支援。今日透過呢個頁面落單，輸入優惠碼『AURORA88』即享 88 折！多謝大家！」</p></div></div>
</div></section>

<!-- 9. 售後與促單 CTA -->
<section id="buy" style="border:none"><div class="wrap">
  <div class="final">
    <span class="tag">LIMITED OFFER</span>
    <h2>立即開啟你嘅私人聲音空間</h2>
    <p class="sub" style="margin-bottom:10px">原價 HK$899 · 輸入優惠碼 <b style="color:var(--c1)">AURORA88</b> 享 88 折（折實 HK$791）</p>
    <div class="timer" id="countdown">
      <div><b id="th">02</b><small>小時</small></div>
      <div><b id="tm">45</b><small>分鐘</small></div>
      <div><b id="ts">18</b><small>秒</small></div>
    </div>
    <div class="warranty">
      <div><b>🛡️ 12 個月原廠保養</b><span>非人為損壞一換一服務</span></div>
      <div><b>🔄 30 日無理由退換</b><span>拆封試聽唔啱包退包換</span></div>
      <div><b>🎧 終身技術支援</b><span>專屬客服一對一調音指導</span></div>
    </div>
    <div style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap">
      <button class="btn" onclick="copyCode('AURORA88')">複製優惠碼並立即下單</button>
      <a class="btn ghost" href="#top">返回頂部</a>
    </div>
  </div>
</div></section>

<footer>
  <div class="wrap">© 2026 AURORA AUDIO 極光音響. All Rights Reserved.｜展示與演示專用頁面</div>
</footer>

<div class="toast" id="toast">已複製優惠碼：AURORA88</div>

<script>
function setTheme(c1, c2, c3, name, el) {
  document.documentElement.style.setProperty('--c1', c1);
  document.documentElement.style.setProperty('--c2', c2);
  document.documentElement.style.setProperty('--c3', c3);
  document.getElementById('colorName').textContent = name;
  document.getElementById('stageLabel').textContent = name.toUpperCase();
  document.querySelectorAll('.swatch').forEach(s => s.classList.remove('active'));
  el.classList.add('active');
}

function copyCode(code) {
  if (navigator.clipboard) {
    navigator.clipboard.writeText(code).catch(()=>{});
  }
  const t = document.getElementById('toast');
  t.textContent = '已複製優惠碼：' + code + '（結帳自動享 88 折）';
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 2800);
}

let totalSeconds = 2 * 3600 + 45 * 60 + 18;
setInterval(() => {
  if (totalSeconds <= 0) return;
  totalSeconds--;
  const h = String(Math.floor(totalSeconds / 3600)).padStart(2, '0');
  const m = String(Math.floor((totalSeconds % 3600) / 60)).padStart(2, '0');
  const s = String(totalSeconds % 60).padStart(2, '0');
  document.getElementById('th').textContent = h;
  document.getElementById('tm').textContent = m;
  document.getElementById('ts').textContent = s;
}, 1000);
</script>
</body>
</html>"""

with open("aurora-landing-page.html", "w", encoding="utf-8") as f:
    f.write(html_content)
print("File saved successfully.")