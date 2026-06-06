def get_css():
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Bebas+Neue&family=JetBrains+Mono:wght@400;500&display=swap');
:root{
    --bg:#050810; --bg2:#0C1120; --bg3:#111827; --bg4:#1a2235;
    --blue:#4F8EF7; --blue2:#2563EB; --cyan:#22D3EE;
    --green:#34D399; --red:#F87171; --amber:#FBBF24;
    --text:#FFFFFF; --muted:#94A3B8;
    --border:rgba(79,142,247,0.15); --border2:rgba(255,255,255,0.06);
}
html,body,[class*="css"]{
    font-family:'Space Grotesk',sans-serif!important;
    background:var(--bg)!important; color:var(--text)!important;
}
.stApp{background:var(--bg)!important;}
#MainMenu,footer,header{visibility:hidden;}
.block-container{padding:0!important;max-width:100%!important;padding-top:0!important;}
[data-testid="stAppViewContainer"]{padding-top:0!important;}
::-webkit-scrollbar{width:4px;}
::-webkit-scrollbar-thumb{background:var(--blue2);border-radius:4px;}

.topnav{
    background:rgba(5,8,16,0.92); backdrop-filter:blur(20px);
    border-bottom:1px solid var(--border2);
    padding:0 4rem; display:flex; align-items:center;
    justify-content:space-between; height:80px;
    position:sticky; top:0; z-index:999;
}
.nav-brand{
    font-family:'Bebas Neue',sans-serif; font-size:2rem;
    letter-spacing:0.1em;
    background:linear-gradient(90deg,var(--blue),var(--cyan));
    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
}
.nav-pill{
    background:rgba(34,211,238,0.1); border:1px solid rgba(34,211,238,0.25);
    border-radius:100px; padding:5px 14px; font-size:0.72rem;
    font-weight:700; letter-spacing:0.08em; color:var(--cyan); text-transform:uppercase;
}
.nav-right{display:flex;align-items:center;gap:12px;font-size:0.82rem;color:var(--muted);}
.nav-dot{
    width:8px;height:8px;background:var(--green);border-radius:50%;
    box-shadow:0 0 8px var(--green);animation:pulse 2s infinite;
}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1);}50%{opacity:0.5;transform:scale(0.85);}}

.main-wrap{max-width:1400px;margin:0 auto;padding:0!important;padding-bottom:6rem!important;}

.hero{
    display:grid; grid-template-columns:1.1fr 0.9fr; gap:5rem;
    align-items:center; margin-bottom:3rem; padding:4rem 5rem;
    background:linear-gradient(135deg,#080d1c 0%,#0d1626 50%,#080d1c 100%);
    border:1px solid var(--border); border-radius:40px;
    position:relative; overflow:hidden;
}
.htag{
    display:inline-flex;align-items:center;gap:6px;
    background:rgba(34,211,238,0.1);border:1px solid rgba(34,211,238,0.25);
    border-radius:100px;padding:5px 14px;font-size:0.7rem;font-weight:700;
    letter-spacing:0.1em;text-transform:uppercase;color:var(--cyan);margin-bottom:1rem;
}
.htitle{
    font-family:'Bebas Neue',sans-serif;font-size:5.5rem;line-height:0.8;
    letter-spacing:0.04em;margin:0 0 1.5rem;
    background:linear-gradient(160deg,#F0F6FF 20%,#4F8EF7 60%,#22D3EE 100%);
    -webkit-background-clip:text;-webkit-text-fill-color:transparent;
}
.hsub{font-size:1.4rem;color:var(--muted);line-height:1.6;max-width:700px;}
.hstats{display:flex;gap:4rem;margin-top:2.5rem;}
.hstat-val{font-family:'Bebas Neue',sans-serif;font-size:3.5rem;color:var(--blue);line-height:1;}
.hstat-lbl{font-size:0.9rem;font-weight:700;letter-spacing:0.12em;text-transform:uppercase;color:var(--muted);}
.mini-cards{display:flex;flex-direction:column;gap:10px;position:relative;z-index:2;}
.mc{
    background:rgba(255,255,255,0.04);border:1px solid var(--border2);
    border-radius:12px;padding:10px 14px;display:flex;align-items:center;
    gap:12px;transition:border-color 0.2s;
}
.mc:hover{border-color:var(--border);}
.mc-icon{width:36px;height:36px;border-radius:9px;display:flex;align-items:center;justify-content:center;font-size:1rem;flex-shrink:0;}
.mc-icon.b{background:rgba(79,142,247,0.15);}
.mc-icon.g{background:rgba(52,211,153,0.15);}
.mc-icon.a{background:rgba(251,191,36,0.15);}
.mc-info{flex:1;}
.mc-title{font-size:1.1rem;font-weight:700;color:var(--text);}
.mc-desc{font-size:0.95rem;color:var(--muted);}
.mc-badge{font-family:'JetBrains Mono',monospace;font-size:0.8rem;padding:4px 12px;border-radius:6px;flex-shrink:0;}
.mc-badge.g{background:rgba(52,211,153,0.15);color:var(--green);}

.sec-label{
    display:flex;align-items:center;gap:12px;
    font-size:1rem;font-weight:800;letter-spacing:0.12em;
    text-transform:uppercase;color:var(--muted);margin-bottom:0.8rem;
}
.sec-label::after{content:'';flex:1;height:1px;background:var(--border2);}

.inp-card{background:var(--bg3);border:1px solid var(--border2);border-radius:20px;padding:1.8rem;margin-bottom:1.5rem;}

.stTextArea textarea{
    background:var(--bg2)!important;border:1px solid rgba(79,142,247,0.2)!important;
    border-radius:20px!important;color:var(--text)!important;
    font-family:'Space Grotesk',sans-serif!important;font-size:1.3rem!important;
    padding:1.5rem 2rem!important;
}
.stTextArea textarea:focus{border-color:var(--blue)!important;box-shadow:0 0 0 3px rgba(79,142,247,0.12)!important;}
.stTextArea label{display:none!important;}
.stSlider label{font-size:1.1rem!important;font-weight:700!important;color:var(--muted)!important;text-transform:uppercase!important;letter-spacing:0.08em!important;}
.stButton>button{
    background:linear-gradient(135deg,#2563EB,#0891B2)!important;color:white!important;
    border:none!important;border-radius:16px!important;padding:1.2rem 3rem!important;
    font-family:'Space Grotesk',sans-serif!important;font-size:1.3rem!important;
    font-weight:700!important;width:100%!important;letter-spacing:0.04em!important;
    box-shadow:0 4px 24px rgba(37,99,235,0.35)!important;transition:all 0.25s!important;
}
.stButton>button:hover{transform:translateY(-2px)!important;box-shadow:0 8px 32px rgba(37,99,235,0.5)!important;}

.res-grid{display:grid;grid-template-columns:1fr 1fr;gap:1.2rem;margin-bottom:1.2rem;}
.rc{
    background:var(--bg3);border-radius:20px;padding:1.8rem;
    border:1px solid var(--border2);transition:transform 0.2s;
}
.rc:hover{transform:translateY(-3px);}
.rc.fake{border-color:rgba(248,113,113,0.3);box-shadow:0 0 40px rgba(248,113,113,0.08);}
.rc.real{border-color:rgba(52,211,153,0.3);box-shadow:0 0 40px rgba(52,211,153,0.08);}
.rc.pos{border-color:rgba(52,211,153,0.3);box-shadow:0 0 40px rgba(52,211,153,0.08);}
.rc.neg{border-color:rgba(248,113,113,0.3);box-shadow:0 0 40px rgba(248,113,113,0.08);}
.rc-head{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:1.2rem;}
.rc-icon{width:48px;height:48px;border-radius:13px;display:flex;align-items:center;justify-content:center;font-size:1.4rem;}
.rc-icon.r{background:rgba(248,113,113,0.15);}
.rc-icon.g{background:rgba(52,211,153,0.15);}
.rc-type{font-size:0.9rem;font-weight:800;letter-spacing:0.12em;text-transform:uppercase;color:var(--muted);text-align:right;margin-bottom:6px;}
.rc-tag{font-family:'JetBrains Mono',monospace;font-size:0.8rem;color:var(--muted);border:1px solid var(--border2);border-radius:6px;padding:4px 10px;display:block;text-align:right;}
.rc-verdict{font-family:'Bebas Neue',sans-serif;font-size:3rem;letter-spacing:0.08em;line-height:1;margin-bottom:1.5rem;}
.rc-verdict.r{color:var(--red);}
.rc-verdict.g{color:var(--green);}
.bar-track{background:rgba(255,255,255,0.06);border-radius:100px;height:6px;overflow:hidden;margin-bottom:5px;}
.bar-fill{height:100%;border-radius:100px;}
.bar-fill.r{background:linear-gradient(90deg,#EF4444,#F87171);}
.bar-fill.g{background:linear-gradient(90deg,#10B981,#34D399);}
.bar-row{display:flex;justify-content:space-between;margin-bottom:0.8rem;}
.bar-lbl{font-size:1rem;color:var(--muted);}
.bar-val{font-family:'JetBrains Mono',monospace;font-size:1.1rem;color:var(--text);font-weight:700;}

.signal-box{background:var(--bg2);border:1px solid var(--border2);border-radius:10px;padding:0.8rem 1rem;margin-top:0.5rem;}
.signal-row{display:flex;justify-content:space-between;align-items:center;padding:8px 0;font-size:1rem;border-bottom:1px solid rgba(255,255,255,0.04);}
.signal-row:last-child{border-bottom:none;}
.signal-name{color:var(--muted);}
.sig-fake{color:var(--red);font-family:'JetBrains Mono',monospace;font-weight:600;}
.sig-real{color:var(--green);font-family:'JetBrains Mono',monospace;font-weight:600;}
.sig-amber{color:var(--amber);font-family:'JetBrains Mono',monospace;font-weight:600;}
.rc-desc{margin-top:0.8rem;font-size:0.95rem;color:var(--muted);line-height:1.65;border-top:1px solid var(--border2);padding-top:0.8rem;}

.vbanner{border-radius:16px;padding:1.2rem 1.8rem;display:flex;align-items:center;gap:1rem;margin-bottom:1.2rem;border:1px solid;}
.vbanner-icon{font-size:1.5rem;flex-shrink:0;}
.vbanner-text{font-size:0.92rem;font-weight:500;line-height:1.5;flex:1;}

.review-display{
    background:var(--bg3);border:1px solid var(--border2);
    border-left:4px solid var(--blue);border-radius:14px;
    padding:1.4rem 1.8rem;font-size:0.9rem;line-height:1.8;
    color:var(--text);font-style:italic;margin-bottom:1.5rem;
}
.review-meta{margin-top:0.7rem;font-style:normal;font-size:0.72rem;color:var(--muted);display:flex;align-items:center;gap:8px;}

.how-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-bottom:1.5rem;}
.how-card{background:var(--bg3);border:1px solid var(--border2);border-radius:16px;padding:1.5rem;position:relative;overflow:hidden;transition:border-color 0.2s;}
.how-card:hover{border-color:var(--border);}
.how-num{font-family:'Bebas Neue',sans-serif;font-size:4rem;color:rgba(79,142,247,0.1);line-height:1;position:absolute;top:10px;right:16px;}
.how-dot{width:36px;height:36px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:1rem;margin-bottom:0.8rem;}
.how-dot.blue{background:rgba(79,142,247,0.15);}
.how-dot.cyan{background:rgba(34,211,238,0.15);}
.how-dot.green{background:rgba(52,211,153,0.15);}
.how-title{font-size:1.4rem;font-weight:700;color:var(--text);margin-bottom:0.8rem;}
.how-desc{font-size:1.1rem;color:var(--muted);line-height:1.6;}

.tech-wrap{display:flex;flex-wrap:wrap;gap:8px;}
.tech-chip{background:rgba(79,142,247,0.08);border:1px solid rgba(79,142,247,0.2);border-radius:10px;padding:8px 18px;font-size:1rem;font-weight:700;color:var(--cyan);font-family:'JetBrains Mono',monospace;}
.footer{text-align:center;padding:2rem 0 1rem;border-top:1px solid var(--border2);margin-top:3rem;font-size:0.78rem;color:var(--muted);line-height:1.8;}
.footer strong{color:var(--blue);}
hr{border-color:var(--border2)!important;opacity:1!important;margin:2rem 0!important;}
@media (max-width: 992px) {
    .hero, .res-grid, .how-grid { grid-template-columns: 1fr!important; gap: 1.5rem!important; }
    .hero { padding: 1.5rem!important; text-align: center; }
    .htitle { font-size: 3rem!important; }
    .hstats { justify-content: center; }
    .hsub { margin: 0 auto; }
}
</style>
"""
