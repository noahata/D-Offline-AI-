from flask import Flask, render_template_string, Response
import os

app = Flask(__name__)

PLAY_STORE = "https://play.google.com/store/apps/details?id=com.noah.d2ai_store"
TELEGRAM = "https://t.me/D_square_AI"
TIKTOK = "https://www.tiktok.com/@d_square_offline"
YOUTUBE = "https://www.youtube.com/@Noah_Technician"

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1200, initial-scale=0.32, minimum-scale=0.25, maximum-scale=2.0, user-scalable=yes">
<meta name="theme-color" content="#080b14">
<title>D² Offline AI — Intelligence Without Internet</title>
<meta name="description" content="Experience AI directly on your Android phone without an internet connection. Download D² Offline AI and learn how to import AI models.">
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

:root {
    --bg:#080b14; --panel:#111a2a; --blue:#438cff;
    --cyan:#39d6f2; --white:#f7f9ff; --muted:#929eb2;
    --border:rgba(255,255,255,.09);
}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--white);font-family:Inter,Arial,sans-serif;overflow-x:auto;min-width:1200px}
a{text-decoration:none;color:inherit}
.container{width:1150px;margin:0 auto}
nav{min-height:80px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--border);position:relative;z-index:5}
.logo{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:900;letter-spacing:-1px}
.logo-icon{width:42px;height:42px;display:block;object-fit:contain;border-radius:11px}
.logo span{color:#55a6ff}
.nav-links{display:flex;align-items:center;gap:25px}
.nav-links a{color:#a8b4c7;font-size:12px;font-weight:600}
.nav-links a:hover{color:white}
.nav-download{background:white;color:#080b14!important;padding:12px 17px;border-radius:8px}
.hero{min-height:650px;display:flex;align-items:center;background:radial-gradient(ellipse at 75% 45%,#123c7855,transparent 40%),radial-gradient(ellipse at 20% 10%,#132c5240,transparent 45%)}
.hero-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:35px;align-items:center;padding:70px 0}
.eyebrow{display:inline-flex;align-items:center;gap:10px;border:1px solid #428bff55;background:#2678d51a;color:#7eb8ff;padding:9px 15px;border-radius:30px;font-size:11px;font-weight:800;letter-spacing:1.5px;margin-bottom:25px}
.dot{width:7px;height:7px;background:#41d5ee;border-radius:50%;box-shadow:0 0 12px #41d5ee}
.hero h1{font-size:clamp(48px,6vw,76px);font-weight:900;letter-spacing:-4px;line-height:1.04}
.gradient-text{background:linear-gradient(100deg,#65a7ff,#39d9ee);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero-description{color:var(--muted);font-size:15px;line-height:1.9;max-width:490px;margin:25px 0 32px}
.actions{display:flex;gap:13px;flex-wrap:wrap}
.btn{display:inline-flex;justify-content:center;align-items:center;padding:15px 22px;border-radius:9px;font-weight:800;font-size:13px;transition:.25s}
.btn-primary{color:white;background:linear-gradient(110deg,#3488ff,#2674df);box-shadow:0 8px 30px #3285ff35}
.btn-primary:hover{transform:translateY(-4px);box-shadow:0 12px 35px #3285ff65}
.btn-outline{border:1px solid #526079;color:white}
.btn-outline:hover{border-color:#58a8ff;background:#ffffff09}
.hero-note{color:#78869c;font-size:10px;margin-top:20px}
.visual{min-height:440px;display:grid;place-items:center;position:relative}
.orbit{position:absolute;width:370px;height:370px;border:1px solid #438cff35;border-radius:50%;box-shadow:0 0 100px #2479ff16}
.orbit:before{content:"";position:absolute;inset:35px;border:1px dashed #51aaff40;border-radius:50%}
.glow{position:absolute;width:250px;height:250px;background:#257cff;filter:blur(110px);opacity:.3}
.phone{width:235px;height:420px;background:linear-gradient(145deg,#19263b,#090f1b);border:2px solid #52647c;border-radius:35px;padding:12px;position:relative;z-index:2;box-shadow:0 35px 90px #000b,0 0 45px #3b89ff25;transform:rotate(-5deg);animation:float 5s ease-in-out infinite}
@keyframes float{0%,100%{transform:translateY(0) rotate(-5deg)}50%{transform:translateY(-15px) rotate(-3deg)}}
.phone-screen{height:100%;border-radius:25px;background:#090e19;padding:20px 13px;overflow:hidden}
.phone-top{display:flex;justify-content:space-between;font-size:10px;color:#93a6c2;margin-bottom:27px}
.app-mark{width:48px;height:48px;display:block;object-fit:contain;border-radius:13px;margin-bottom:18px}
.phone-screen h3{font-size:18px;margin-bottom:5px}
.phone-screen .sub{font-size:9px;color:#7f8da5}
.chat{margin-top:26px;display:grid;gap:13px}
.message{background:#16243a;padding:11px;border-radius:10px 10px 10px 2px;color:#d4e1f4;font-size:9px;line-height:1.6}
.message.answer{background:#174c85;border-radius:10px 10px 2px 10px;margin-left:25px}
.status{margin-top:24px;border:1px solid #258e7655;color:#59dfb1;padding:10px;text-align:center;border-radius:9px;font-size:9px}
.float-card{position:absolute;z-index:3;background:#17243a;border:1px solid #536d9250;border-radius:12px;padding:15px;box-shadow:0 15px 40px #0008;font-size:11px}
.float-card strong{display:block;margin-top:5px;font-size:13px}
.float-blue{color:#67adff}
.card-one{top:65px;right:-5px}
.card-two{bottom:60px;left:-15px}
.trust{border-top:1px solid var(--border);border-bottom:1px solid var(--border);background:#0b111e;padding:27px 0}
.trust-grid{display:grid;grid-template-columns:repeat(3,1fr);text-align:center}
.trust-item{border-right:1px solid var(--border)}
.trust-item:last-child{border:0}
.trust-item strong{font-size:14px}
.trust-item p{font-size:11px;color:var(--muted);margin-top:5px}
section.content{padding:100px 0}
.section-heading{text-align:center;max-width:650px;margin:0 auto 55px}
.section-heading .small{color:#60a8ff;font-size:11px;font-weight:800;letter-spacing:2px}
.section-heading h2{font-size:clamp(30px,4vw,43px);letter-spacing:-1.7px;margin:14px 0}
.section-heading p{color:var(--muted);line-height:1.8;font-size:14px}
.features{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.feature{background:linear-gradient(145deg,#141e30,#0d1421);border:1px solid var(--border);border-radius:16px;padding:30px;transition:.3s}
.feature:hover{transform:translateY(-7px);border-color:#438cff80;box-shadow:0 15px 45px #0005}
.feature-icon{width:48px;height:48px;display:grid;place-items:center;background:#398cff20;border:1px solid #438cff35;border-radius:13px;font-size:23px;margin-bottom:23px}
.feature h3{font-size:17px;margin-bottom:10px}
.feature p{font-size:13px;line-height:1.8;color:var(--muted)}
.guide-section{background:#0b111d;border-top:1px solid var(--border);border-bottom:1px solid var(--border)}
.steps{max-width:750px;margin:auto}
.step{display:flex;gap:20px;padding:23px;margin-bottom:15px;background:#121d2d;border:1px solid var(--border);border-radius:13px;transition:.25s}
.step:hover{border-color:#438cff75}
.step-number{flex-shrink:0;width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:linear-gradient(135deg,#438cff,#25b9e8);font-weight:900}
.step h3{font-size:15px;margin-bottom:6px}
.step p{font-size:12px;color:var(--muted);line-height:1.8}
.warning{background:#392b17;border:1px solid #87602c;padding:20px;border-radius:12px;margin-top:25px;color:#f6d18c;font-size:13px;line-height:1.8}
.download-panel{position:relative;overflow:hidden;padding:75px 25px;text-align:center;border:1px solid #438cff55;border-radius:22px;background:radial-gradient(ellipse at 50% 0%,#2876d944,transparent 65%),#111c2d}
.download-panel h2{font-size:clamp(30px,4vw,44px);letter-spacing:-1.5px}
.download-panel p{color:var(--muted);font-size:14px;margin:15px auto 28px;max-width:520px;line-height:1.8}
.socials{display:grid;grid-template-columns:repeat(3,1fr);gap:17px}
.social{background:#121d2d;border:1px solid var(--border);border-radius:14px;padding:25px;transition:.25s}
.social:hover{transform:translateY(-5px);border-color:#438cff80}
.social .symbol{font-size:27px;margin-bottom:15px}
.social h3{font-size:16px}
.social p{font-size:12px;color:var(--muted);margin:6px 0 18px}
.social a{color:#67aaff;font-size:12px;font-weight:800}
footer{border-top:1px solid var(--border);padding:45px 0 25px;background:#070a12}
.footer-top{display:flex;justify-content:space-between;gap:25px;flex-wrap:wrap;margin-bottom:35px}
.footer-description{max-width:300px;color:var(--muted);font-size:12px;line-height:1.8;margin-top:15px}
.footer-links{display:flex;gap:20px;flex-wrap:wrap}
.footer-links a{color:#9aa9bf;font-size:12px}
.footer-bottom{border-top:1px solid var(--border);padding-top:22px;text-align:center;color:#718096;font-size:11px;line-height:1.8}
@media(max-width:0px){
.hero-grid{grid-template-columns:1fr;text-align:center}
.hero-description{margin-left:auto;margin-right:auto}
.actions{justify-content:center}
.visual{min-height:450px}
.features{grid-template-columns:repeat(2,1fr)}
}
@media(max-width:0px){
nav{min-height:70px}
.logo{font-size:15px}
.logo-icon{width:36px;height:36px}
.nav-links{gap:10px}
.nav-links a{font-size:10px}
.nav-download{padding:10px!important}
.hero{min-height:auto}
.hero-grid{padding:70px 0 35px}
.hero h1{font-size:49px;letter-spacing:-3px}
.hero-description{font-size:14px}
.visual{transform:scale(.88);margin:-15px 0}
.features,.socials{grid-template-columns:1fr}
.trust-grid{gap:10px}
.trust-item strong{font-size:11px}
.trust-item p{font-size:9px}
section.content{padding:75px 0}
.step{padding:17px;gap:13px}
.footer-top{flex-direction:column}
}
</style>
</head>
<body>
<div class="container">
<nav>
<a href="#" class="logo"><img class="logo-icon" src="https://imglink.cc/cdn/yXhtZ1KJRi.png" alt="D² Offline AI logo">D² <span>OFFLINE AI</span></a>
<div class="nav-links">
<a href="#features">Features</a>
<a href="#guide">Tutorial</a>
<a href="#social">Community</a>
<a class="nav-download" href="{{play_store}}">Download ↗</a>
</div>
</nav>
</div>

<header class="hero">
<div class="container hero-grid">
<div>
<div class="eyebrow"><span class="dot"></span> AI POWERED. OFFLINE READY.</div>
<h1>Intelligence<br>Without<br><span class="gradient-text">Internet.</span></h1>
<p class="hero-description">Meet a different way to experience artificial intelligence. Run AI directly on your Android phone with D² Offline AI. Your AI experience doesn't have to depend on connectivity.</p>
<div class="actions">
<a href="{{play_store}}" class="btn btn-primary">▶ Google Play Download</a>
<a href="#guide" class="btn btn-outline">Explore How It Works →</a>
</div>
<p class="hero-note">ANDROID APP &nbsp; • &nbsp; LOCAL AI MODELS &nbsp; • &nbsp; OFFLINE CHAT</p>
</div>
<div class="visual">
<div class="glow"></div><div class="orbit"></div>
<div class="float-card card-one"><span class="float-blue">✦ AI EXPERIENCE</span><strong>On-device AI</strong></div>
<div class="phone"><div class="phone-screen">
<div class="phone-top"><span>9:41</span><span>● ● ●</span></div>
<img class="app-mark" src="https://imglink.cc/cdn/yXhtZ1KJRi.png" alt="D² app logo">
<h3>Welcome to D²</h3><p class="sub">Your AI assistant is ready.</p>
<div class="chat">
<div class="message">Hello! What can you help me with today?</div>
<div class="message answer">Explain artificial intelligence.</div>
<div class="message">Artificial intelligence enables computers to perform tasks that typically require human intelligence.</div>
</div>
<div class="status">● OFFLINE AI READY</div>
</div></div>
<div class="float-card card-two"><span class="float-blue">✦ CONNECTIVITY</span><strong>Internet Not Required*</strong></div>
</div>
</div>
</header>

<div class="trust"><div class="container trust-grid">
<div class="trust-item"><strong>📱 Android</strong><p>Mobile AI experience</p></div>
<div class="trust-item"><strong>📦 AI Models</strong><p>Import supported models</p></div>
<div class="trust-item"><strong>⚡ Offline</strong><p>Chat without internet</p></div>
</div></div>

<section class="content" id="features"><div class="container">
<div class="section-heading">
<span class="small">THE EXPERIENCE</span>
<h2>AI, Reimagined for Your Phone.</h2>
<p>A mobile AI experience designed to bring artificial intelligence closer to you.</p>
</div>
<div class="features">
<div class="feature"><div class="feature-icon">◉</div><h3>Offline Intelligence</h3><p>Chat with your imported AI model without needing an active internet connection.</p></div>
<div class="feature"><div class="feature-icon">▣</div><h3>Model Import</h3><p>Import compatible AI model ZIP files directly into the application.</p></div>
<div class="feature"><div class="feature-icon">✧</div><h3>AI Assistance</h3><p>Ask questions, explore ideas and get AI-generated responses.</p></div>
<div class="feature"><div class="feature-icon">⌘</div><h3>Mobile Experience</h3><p>Take your AI assistant with you wherever your phone goes.</p></div>
<div class="feature"><div class="feature-icon">◈</div><h3>Local Processing</h3><p>Supported AI models run locally on your device.</p></div>
<div class="feature"><div class="feature-icon">⚡</div><h3>Ready Anytime</h3><p>Once setup is complete, use your imported model offline.</p></div>
</div>
</div></section>

<section class="content guide-section" id="guide"><div class="container">
<div class="section-heading">
<span class="small">GETTING STARTED</span>
<h2>Start Using AI in 6 Steps.</h2>
<p>New to D² Offline AI? Follow this simple guide to set up your first model.</p>
</div>
<div class="steps">
<div class="step"><div class="step-number">01</div><div><h3>Download the Application</h3><p>Install D² Offline AI from the Google Play Store.</p></div></div>
<div class="step"><div class="step-number">02</div><div><h3>Join Our Telegram Channel</h3><p>Visit our official Telegram channel to find available AI models.</p></div></div>
<div class="step"><div class="step-number">03</div><div><h3>Download an AI Model</h3><p>Download a model ZIP file compatible with D² Offline AI.</p></div></div>
<div class="step"><div class="step-number">04</div><div><h3>Open D² Offline AI</h3><p>Launch the app and locate IMPORT MODEL (.ZIP).</p></div></div>
<div class="step"><div class="step-number">05</div><div><h3>Import Your Model</h3><p>Select the downloaded ZIP file and wait until the import process finishes.</p></div></div>
<div class="step"><div class="step-number">06</div><div><h3>Start Your AI Conversation</h3><p>Open the chat and start asking your AI questions offline.</p></div></div>
<div class="warning"><strong>⚠ IMPORTANT INSTALLATION TIP</strong><br>Do not extract the ZIP file. Select the original ZIP file directly inside the application. Make sure your phone has enough free storage and that the model is supported.</div>
<div style="text-align:center;margin-top:30px"><a href="{{telegram}}" class="btn btn-primary">Get AI Models on Telegram ↗</a></div>
</div>
</div></section>

<section class="content"><div class="container">
<div class="download-panel">
<div class="eyebrow"><span class="dot"></span> YOUR AI. YOUR DEVICE.</div>
<h2>No Internet.<br><span class="gradient-text">No Problem.</span></h2>
<p>Experience the power of offline AI. Download D² Offline AI and get started today.</p>
<a href="{{play_store}}" class="btn btn-primary">▶ Download on Google Play</a>
</div>
</div></section>

<section class="content" id="social"><div class="container">
<div class="section-heading">
<span class="small">STAY CONNECTED</span>
<h2>Join the D² Community.</h2>
<p>Follow our journey. Get tutorials, announcements, updates and new AI model releases.</p>
</div>
<div class="socials">
<div class="social"><div class="symbol">♪</div><h3>TikTok</h3><p>@d_square_offline</p><a href="{{tiktok}}" target="_blank" rel="noopener">FOLLOW ON TIKTOK ↗</a></div>
<div class="social"><div class="symbol">▶</div><h3>YouTube</h3><p>@Noah_Technician</p><a href="{{youtube}}" target="_blank" rel="noopener">SUBSCRIBE ↗</a></div>
<div class="social"><div class="symbol">✈</div><h3>Telegram</h3><p>@D_square_AI</p><a href="{{telegram}}" target="_blank" rel="noopener">JOIN CHANNEL ↗</a></div>
</div>
</div></section>

<footer><div class="container">
<div class="footer-top">
<div>
<a href="#" class="logo"><img class="logo-icon" src="https://imglink.cc/cdn/yXhtZ1KJRi.png" alt="D² Offline AI logo">D² <span>OFFLINE AI</span></a>
<p class="footer-description">Bringing artificial intelligence closer to everyone. Experience AI directly on your phone.</p>
</div>
<div class="footer-links">
<a href="#features">Features</a><a href="#guide">How to Use</a>
<a href="{{play_store}}">Google Play</a><a href="{{telegram}}">Telegram</a>
</div>
</div>
<div class="footer-bottom">© 2026 D² Offline AI. All rights reserved.<br>No Internet. No Problem. Just AI.</div>
</div></footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML,
        play_store=PLAY_STORE,
        telegram=TELEGRAM,
        tiktok=TIKTOK,
        youtube=YOUTUBE
    )

@app.route("/sitemap.xml")
def sitemap():
    xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://d-offline-ai.onrender.com/</loc>
  </url>
</urlset>"""
    return Response(xml, mimetype="application/xml")

@app.route("/robots.txt")
def robots():
    content = "User-agent: *\nAllow: /\nSitemap: https://d-offline-ai.onrender.com/sitemap.xml\n"
    return Response(content, mimetype="text/plain")

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
