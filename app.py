"""
🎥 AI Video Assistant — a vibrant, glassmorphic Streamlit UI.

Run with:
    pip install streamlit
    streamlit run streamlit_app.py
"""

import time
import streamlit as st

# ──────────────────────────────────────────────────────────────────────────────
# Page config
# ──────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Video Assistant",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────────────────────
# Global CSS — aurora, glass, gradients, animations
# ──────────────────────────────────────────────────────────────────────────────
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@500;600;700&display=swap');

:root{
  --bg:#050816;
  --bg-2:#0a0a1f;
  --grad-1: linear-gradient(135deg,#8B5CF6 0%,#EC4899 100%);
  --grad-2: linear-gradient(135deg,#3B82F6 0%,#06B6D4 100%);
  --grad-3: linear-gradient(135deg,#F97316 0%,#FACC15 100%);
  --grad-4: linear-gradient(135deg,#10B981 0%,#06B6D4 100%);
  --glass: rgba(255,255,255,0.04);
  --glass-strong: rgba(255,255,255,0.08);
  --border: rgba(255,255,255,0.10);
  --text: #F5F3FF;
  --muted: #A3A1B8;
}

/* Hide default Streamlit chrome */
#MainMenu, header, footer {visibility:hidden;}
.stDeployButton {display:none;}
[data-testid="stToolbar"]{display:none;}
[data-testid="stDecoration"]{display:none;}
[data-testid="stStatusWidget"]{display:none;}

/* Background — deep + aurora blobs */
html, body, [data-testid="stAppViewContainer"]{
  background: radial-gradient(1200px 800px at 10% 0%, #1a0b3d 0%, transparent 60%),
              radial-gradient(900px 700px at 90% 20%, #0b1e5a 0%, transparent 55%),
              radial-gradient(1000px 800px at 50% 100%, #3d0b2e 0%, transparent 60%),
              var(--bg) !important;
  color: var(--text);
  font-family: 'Inter', sans-serif;
}
[data-testid="stHeader"]{background:transparent;}
[data-testid="stAppViewContainer"]{overflow-x:hidden;}

/* Floating aurora blobs */
.aurora{position:fixed; inset:0; z-index:0; pointer-events:none; overflow:hidden;}
.blob{position:absolute; border-radius:50%; filter:blur(80px); opacity:.55; mix-blend-mode:screen;}
.blob.b1{width:520px;height:520px;background:#8B5CF6;top:-120px;left:-120px;animation:float1 18s ease-in-out infinite;}
.blob.b2{width:480px;height:480px;background:#EC4899;top:20%;right:-140px;animation:float2 22s ease-in-out infinite;}
.blob.b3{width:560px;height:560px;background:#06B6D4;bottom:-160px;left:20%;animation:float3 26s ease-in-out infinite;}
.blob.b4{width:380px;height:380px;background:#F97316;top:40%;left:35%;opacity:.35;animation:float1 30s ease-in-out infinite reverse;}

@keyframes float1{0%,100%{transform:translate(0,0) scale(1);}50%{transform:translate(60px,80px) scale(1.1);}}
@keyframes float2{0%,100%{transform:translate(0,0) scale(1);}50%{transform:translate(-80px,40px) scale(1.15);}}
@keyframes float3{0%,100%{transform:translate(0,0) scale(1);}50%{transform:translate(40px,-60px) scale(1.08);}}

/* Content above aurora */
.block-container{position:relative; z-index:1; padding-top:1rem; max-width:1280px;}

/* Hero */
.hero{
  text-align:center; padding:48px 16px 24px;
  animation: fadeUp .9s ease both;
}
.hero h1{
  font-family:'Space Grotesk',sans-serif;
  font-size: clamp(48px, 7vw, 92px);
  font-weight:800; line-height:1.02; letter-spacing:-.03em;
  margin:0;
  background: linear-gradient(90deg,#A78BFA,#EC4899,#06B6D4,#FACC15,#A78BFA);
  background-size: 300% 100%;
  -webkit-background-clip:text; background-clip:text; color:transparent;
  animation: shimmer 8s linear infinite;
  text-shadow: 0 0 60px rgba(139,92,246,.25);
}
.hero p{
  margin-top:14px; font-size:18px; color:var(--muted); max-width:620px; margin-inline:auto;
}
.hero .badge{
  display:inline-flex; gap:8px; align-items:center;
  padding:6px 14px; border-radius:999px;
  background:var(--glass); border:1px solid var(--border);
  font-size:12px; color:#C4B5FD; margin-bottom:18px;
  backdrop-filter: blur(10px);
}
.hero .dot{width:6px;height:6px;border-radius:50%;background:#10B981;box-shadow:0 0 12px #10B981;}

@keyframes shimmer{to{background-position:300% 0;}}
@keyframes fadeUp{from{opacity:0; transform:translateY(20px);}to{opacity:1;transform:none;}}

/* Glass card */
.glass{
  position:relative;
  background: var(--glass);
  border:1px solid var(--border);
  border-radius:22px;
  padding:22px;
  backdrop-filter: blur(18px) saturate(140%);
  -webkit-backdrop-filter: blur(18px) saturate(140%);
  box-shadow: 0 20px 60px -20px rgba(0,0,0,.55), inset 0 1px 0 rgba(255,255,255,.06);
  transition: transform .35s ease, box-shadow .35s ease, border-color .35s ease;
  animation: fadeUp .7s ease both;
}
.glass:hover{transform:translateY(-4px); border-color:rgba(255,255,255,.18);}

/* Gradient border helper */
.gborder{position:relative; border-radius:24px; padding:1px; background:var(--grad-1);}
.gborder.g2{background:var(--grad-2);}
.gborder.g3{background:var(--grad-3);}
.gborder.g4{background:var(--grad-4);}
.gborder > .inner{
  background:#0b0a1c; border-radius:23px; padding:22px;
}

/* Input row */
.input-wrap{
  display:flex; gap:12px; max-width:760px; margin: 22px auto 8px;
  padding:8px; border-radius:18px;
  background: linear-gradient(135deg, rgba(139,92,246,.25), rgba(236,72,153,.25));
  border:1px solid rgba(255,255,255,.10);
  box-shadow: 0 0 40px rgba(139,92,246,.25);
}

/* Streamlit primitives styling */
.stTextInput > div > div > input,
.stTextArea textarea{
  background: rgba(10,8,28,.7) !important;
  color: var(--text) !important;
  border: 1px solid var(--border) !important;
  border-radius: 14px !important;
  padding: 14px 16px !important;
  font-size: 15px !important;
}
.stTextInput > div > div > input:focus,
.stTextArea textarea:focus{
  border-color: #A78BFA !important;
  box-shadow: 0 0 0 4px rgba(167,139,250,.18) !important;
}

/* Buttons */
.stButton > button, .stDownloadButton > button{
  background: var(--grad-1) !important;
  color:white !important; border:none !important;
  padding: 12px 22px !important; border-radius: 14px !important;
  font-weight: 600 !important; letter-spacing:.02em;
  box-shadow: 0 10px 30px -8px rgba(236,72,153,.55), 0 0 0 1px rgba(255,255,255,.06) inset;
  transition: transform .2s ease, box-shadow .2s ease, filter .2s ease;
}
.stButton > button:hover{
  transform: translateY(-2px) scale(1.02);
  filter:brightness(1.08);
  box-shadow: 0 16px 40px -8px rgba(236,72,153,.7), 0 0 0 1px rgba(255,255,255,.10) inset;
}

/* File uploader */
[data-testid="stFileUploader"] section{
  background: rgba(10,8,28,.5) !important;
  border: 1.5px dashed rgba(167,139,250,.45) !important;
  border-radius: 18px !important;
  color: var(--muted) !important;
}
[data-testid="stFileUploader"] section:hover{border-color:#EC4899 !important;}

/* Insight cards */
.insight{
  position:relative; padding:22px; border-radius:22px;
  background: var(--glass); border:1px solid var(--border);
  backdrop-filter: blur(16px);
  overflow:hidden; min-height:180px;
  transition: transform .35s ease, box-shadow .35s ease;
}
.insight:hover{transform:translateY(-6px); box-shadow:0 30px 60px -20px rgba(0,0,0,.6);}
.insight::before{
  content:""; position:absolute; inset:-2px; z-index:-1; border-radius:24px;
  background: var(--grad);  filter: blur(22px); opacity:.35;
}
.insight .ico{font-size:28px;}
.insight .count{
  display:inline-flex; align-items:center; justify-content:center;
  min-width:34px; height:28px; padding:0 10px;
  border-radius:999px; font-weight:700; font-size:13px; color:white;
  background: var(--grad); box-shadow:0 6px 20px -6px rgba(0,0,0,.5);
}
.insight h4{margin:10px 0 6px; font-size:18px; font-weight:700;}
.insight p{color:var(--muted); font-size:14px; margin:0;}
.insight ul{margin:10px 0 0; padding-left:18px; color:#D6D3E8; font-size:14px;}
.insight ul li{margin:4px 0;}

.g-purple{--grad: linear-gradient(135deg,#8B5CF6,#EC4899);}
.g-blue  {--grad: linear-gradient(135deg,#3B82F6,#06B6D4);}
.g-orange{--grad: linear-gradient(135deg,#F97316,#FACC15);}
.g-green {--grad: linear-gradient(135deg,#10B981,#06B6D4);}

/* Title card */
.title-card{
  padding:30px 28px; border-radius:26px;
  background: linear-gradient(135deg, rgba(139,92,246,.18), rgba(6,182,212,.14));
  border:1px solid rgba(255,255,255,.10);
  display:flex; align-items:center; gap:22px;
  backdrop-filter: blur(20px);
}
.title-card .ico{
  width:64px;height:64px;border-radius:18px; display:grid; place-items:center;
  font-size:30px; background: var(--grad-1);
  box-shadow:0 10px 30px -6px rgba(236,72,153,.55);
  animation: floaty 4s ease-in-out infinite;
}
.title-card h2{
  margin:0; font-family:'Space Grotesk',sans-serif; font-size:34px; font-weight:800; letter-spacing:-.02em;
  background: linear-gradient(90deg,#A78BFA,#F472B6,#22D3EE);
  -webkit-background-clip:text; background-clip:text; color:transparent;
}
.title-card .meta{color:var(--muted); font-size:13px; margin-top:4px;}
@keyframes floaty{0%,100%{transform:translateY(0);}50%{transform:translateY(-6px);}}

/* Summary card */
.summary{
  padding:22px 24px; border-radius:22px;
  background: var(--glass); border:1px solid var(--border);
  border-left: 4px solid transparent;
  border-image: linear-gradient(180deg,#8B5CF6,#EC4899,#06B6D4) 1;
  backdrop-filter: blur(18px);
}
.summary h3{margin:0 0 10px; font-size:14px; letter-spacing:.18em; color:#C4B5FD; text-transform:uppercase;}
.summary p{margin:0; color:#E9E7F7; line-height:1.7; font-size:15.5px;}

/* Section heading */
.h-section{
  display:flex; align-items:center; gap:12px; margin:36px 0 14px;
}
.h-section .pill{
  padding:4px 10px; border-radius:999px; font-size:11px; letter-spacing:.18em;
  background:var(--glass); border:1px solid var(--border); color:#C4B5FD; text-transform:uppercase;
}
.h-section h2{
  margin:0; font-family:'Space Grotesk',sans-serif; font-size:26px; font-weight:700;
  background: linear-gradient(90deg,#fff,#A78BFA); -webkit-background-clip:text; color:transparent;
}

/* Transcript */
.transcript{
  font-family: 'JetBrains Mono', ui-monospace, monospace;
  background: linear-gradient(180deg, rgba(10,8,28,.85), rgba(10,8,28,.6));
  border-radius:18px; padding:18px 20px; border:1px solid var(--border);
  max-height:340px; overflow:auto; color:#D6D3E8; font-size:13.5px; line-height:1.7;
}
.transcript .ts{color:#8B5CF6; font-weight:600;}
.transcript .sp{color:#06B6D4;}

/* Chat */
.bubble{
  max-width: 78%; padding:14px 18px; border-radius:18px; margin:8px 0;
  font-size:15px; line-height:1.55; animation: fadeUp .35s ease both;
  backdrop-filter: blur(14px);
}
.bubble.user{
  margin-left:auto;
  background: var(--grad-1); color:white;
  border-bottom-right-radius:6px;
  box-shadow: 0 14px 30px -10px rgba(236,72,153,.55);
}
.bubble.ai{
  background: rgba(255,255,255,.05); color:#EDEAFB;
  border:1px solid var(--border); border-bottom-left-radius:6px;
}
.typing{display:inline-flex; gap:4px; padding:14px 18px; background:rgba(255,255,255,.05); border-radius:18px; border:1px solid var(--border);}
.typing span{width:7px; height:7px; border-radius:50%; background:#A78BFA; animation:blink 1.2s infinite;}
.typing span:nth-child(2){animation-delay:.2s;background:#EC4899;}
.typing span:nth-child(3){animation-delay:.4s;background:#06B6D4;}
@keyframes blink{0%,80%,100%{opacity:.3; transform:translateY(0);}40%{opacity:1; transform:translateY(-3px);}}

.chip-row{display:flex; flex-wrap:wrap; gap:8px; margin: 6px 0 14px;}
.chip{
  padding:8px 14px; border-radius:999px; font-size:13px; cursor:pointer;
  background: rgba(255,255,255,.05); border:1px solid var(--border); color:#E9E7F7;
  transition: all .25s ease;
}
.chip:hover{background: var(--grad-2); color:white; border-color:transparent; transform:translateY(-2px);}

/* Sidebar */
[data-testid="stSidebar"]{
  background: linear-gradient(180deg, rgba(10,8,28,.95), rgba(10,8,28,.75)) !important;
  border-right:1px solid var(--border);
  backdrop-filter: blur(20px);
}
[data-testid="stSidebar"] *{color:#E9E7F7;}
.sb-logo{
  display:flex; align-items:center; gap:12px; padding:14px 6px 8px;
}
.sb-logo .mark{
  width:44px;height:44px;border-radius:14px;display:grid;place-items:center;
  background: var(--grad-1); font-size:22px;
  box-shadow:0 10px 24px -6px rgba(236,72,153,.55);
  animation: floaty 4s ease-in-out infinite;
}
.sb-logo h3{margin:0; font-family:'Space Grotesk'; font-weight:800; font-size:18px;
  background:linear-gradient(90deg,#A78BFA,#F472B6,#22D3EE);
  -webkit-background-clip:text; color:transparent;}
.sb-logo small{color:var(--muted); font-size:11px; letter-spacing:.16em; text-transform:uppercase;}

.nav-item{
  display:flex; align-items:center; gap:10px;
  padding:10px 12px; border-radius:12px; margin:4px 0;
  background: rgba(255,255,255,.03); border:1px solid transparent;
  cursor:pointer; transition: all .2s ease; font-size:14px;
}
.nav-item:hover{background: rgba(255,255,255,.06); border-color:var(--border);}
.nav-item.active{background: linear-gradient(135deg, rgba(139,92,246,.25), rgba(236,72,153,.20)); border-color: rgba(167,139,250,.4);}
.nav-item .ico{width:26px;height:26px;border-radius:8px; display:grid; place-items:center; background: var(--grad-2); font-size:13px;}

.stat{
  display:flex; justify-content:space-between; align-items:center;
  padding:10px 12px; border-radius:12px; background:var(--glass); border:1px solid var(--border);
  margin:6px 0; font-size:13px;
}
.stat b{font-family:'Space Grotesk'; font-weight:700;}
.badge-pill{padding:3px 10px; border-radius:999px; font-size:11px; font-weight:600; color:white;}
.bp-purple{background:var(--grad-1);}
.bp-blue{background:var(--grad-2);}
.bp-green{background:var(--grad-4);}

/* Loading steps */
.step{
  display:flex; align-items:center; gap:14px; padding:14px 16px;
  border-radius:16px; background: var(--glass); border:1px solid var(--border);
  margin:8px 0; backdrop-filter: blur(14px);
  transition: all .35s ease;
}
.step.active{
  background: linear-gradient(135deg, rgba(139,92,246,.18), rgba(236,72,153,.12));
  border-color: rgba(167,139,250,.45);
  box-shadow: 0 0 30px rgba(139,92,246,.25);
}
.step.done{opacity:.75;}
.step .ico{
  width:40px;height:40px;border-radius:12px; display:grid; place-items:center; font-size:18px;
  background: var(--grad-1);
}
.step.b2 .ico{background:var(--grad-2);}
.step.b3 .ico{background:var(--grad-3);}
.step.b4 .ico{background:var(--grad-4);}
.step.b5 .ico{background: linear-gradient(135deg,#EC4899,#F97316);}
.step .label{font-weight:600;}
.step .sub{font-size:12px; color:var(--muted);}
.step .ring{
  width:18px;height:18px;border-radius:50%; border:2px solid rgba(255,255,255,.15);
  border-top-color:#EC4899; animation:spin 1s linear infinite; margin-left:auto;
}
.step.done .ring{border:none; background:var(--grad-4); position:relative;}
.step.done .ring::after{content:"✓"; position:absolute; inset:0; display:grid; place-items:center; font-size:11px; color:white; font-weight:800;}
@keyframes spin{to{transform:rotate(360deg);}}

/* Misc */
hr{border:none; border-top:1px solid var(--border); margin:18px 0;}
.small{color:var(--muted); font-size:12px;}
.kbd{padding:2px 6px; border-radius:6px; background:rgba(255,255,255,.07); border:1px solid var(--border); font-size:11px; font-family:'JetBrains Mono',monospace;}
</style>

<div class="aurora">
  <div class="blob b1"></div>
  <div class="blob b2"></div>
  <div class="blob b3"></div>
  <div class="blob b4"></div>
</div>
""",
    unsafe_allow_html=True,
)

# ──────────────────────────────────────────────────────────────────────────────
# Session state
# ──────────────────────────────────────────────────────────────────────────────
if "analyzed" not in st.session_state:
    st.session_state.analyzed = False
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "ai", "text": "Hey 👋 I've read the entire video. Ask me anything — summaries, decisions, action items, or quotes."},
    ]
if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = ""

# ──────────────────────────────────────────────────────────────────────────────
# Sidebar
# ──────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """
        <div class="sb-logo">
          <div class="mark">🎥</div>
          <div>
            <h3>Transcribe AI</h3>
            <small>Video Intelligence</small>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div style="margin-top:10px;">
          <div class="nav-item active"><div class="ico">✨</div> New Analysis</div>
          <div class="nav-item"><div class="ico">📚</div> Library</div>
          <div class="nav-item"><div class="ico">💬</div> Conversations</div>
          <div class="nav-item"><div class="ico">⚙️</div> Settings</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<div class='small' style='margin-top:18px;letter-spacing:.18em;text-transform:uppercase;'>Language</div>", unsafe_allow_html=True)
    st.selectbox(" ", ["🇺🇸 English", "🇪🇸 Español", "🇫🇷 Français", "🇩🇪 Deutsch", "🇯🇵 日本語"], label_visibility="collapsed")

    st.markdown("<div class='small' style='margin-top:8px;letter-spacing:.18em;text-transform:uppercase;'>Stats</div>", unsafe_allow_html=True)
    st.markdown(
        """
        <div class="stat"><span>Videos analyzed</span><b>248</b></div>
        <div class="stat"><span>Hours processed</span><b>1,402</b></div>
        <div class="stat"><span>Plan</span><span class="badge-pill bp-purple">PRO</span></div>
        <div class="stat"><span>Status</span><span class="badge-pill bp-green">● Online</span></div>
        <div class="stat"><span>Model</span><span class="badge-pill bp-blue">GPT-5</span></div>
        """,
        unsafe_allow_html=True,
    )

# ──────────────────────────────────────────────────────────────────────────────
# Hero
# ──────────────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="hero">
      <div class="badge"><span class="dot"></span> Real-time AI · v2.4 just shipped</div>
      <h1>🎥 AI Video Assistant</h1>
      <p>Turn any video into insights, actions, decisions and conversations.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Input area
c1, c2 = st.columns([3, 1])
with c1:
    url = st.text_input(
        "YouTube URL",
        placeholder="🔗  Paste a YouTube link, Loom, Zoom recording…",
        label_visibility="collapsed",
    )
with c2:
    analyze = st.button("✨  Analyze", use_container_width=True)

with st.expander("📁  Or drop a video file", expanded=False):
    st.file_uploader(" ", type=["mp4", "mov", "mkv", "webm", "mp3", "wav"], label_visibility="collapsed")

# ──────────────────────────────────────────────────────────────────────────────
# Loading sequence
# ──────────────────────────────────────────────────────────────────────────────
def run_loading():
    steps = [
        ("🎵", "Extracting Audio", "Decoding waveform & sample rate", "b1"),
        ("📝", "Generating Transcript", "Whisper-Large v3 · 99.2% accuracy", "b2"),
        ("🧠", "Summarizing Content", "GPT-5 condensing 42 min → 6 paragraphs", "b3"),
        ("📌", "Extracting Insights", "Pulling actions, decisions, questions", "b4"),
        ("🔍", "Building Knowledge Base", "Embedding into vector store", "b5"),
    ]
    placeholder = st.empty()
    for i in range(len(steps) + 1):
        html = "<div style='max-width:680px;margin:30px auto;'>"
        html += "<div class='h-section' style='justify-content:center;'><span class='pill'>processing</span><h2>Crafting your insights…</h2></div>"
        for j, (ico, label, sub, cls) in enumerate(steps):
            state = "done" if j < i else ("active" if j == i else "")
            html += (
                f"<div class='step {cls} {state}'>"
                f"<div class='ico'>{ico}</div>"
                f"<div><div class='label'>{label}</div><div class='sub'>{sub}</div></div>"
                f"<div class='ring'></div></div>"
            )
        html += "</div>"
        placeholder.markdown(html, unsafe_allow_html=True)
        time.sleep(0.7)
    placeholder.empty()


if analyze:
    run_loading()
    st.session_state.analyzed = True

# ──────────────────────────────────────────────────────────────────────────────
# Results
# ──────────────────────────────────────────────────────────────────────────────
if st.session_state.analyzed:
    # Title card
    st.markdown(
        """
        <div style="margin-top:30px;" class="title-card">
          <div class="ico">🎬</div>
          <div style="flex:1;">
            <h2>The Future of AI Agents — Stanford Talk 2026</h2>
            <div class="meta">⏱ 42:18 · 🎤 Dr. Sarah Chen · 📅 Jun 18, 2026 · 🔤 English</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Summary
    st.markdown("<div class='h-section'><span class='pill'>summary</span><h2>The gist</h2></div>", unsafe_allow_html=True)
    st.markdown(
        """
        <div class="summary">
          <h3>Executive Summary</h3>
          <p>Dr. Chen argues that 2026 marks the inflection point where AI agents move from
          assistants to autonomous collaborators. She walks through three breakthroughs — long-horizon
          planning, cross-app memory, and verifiable tool use — and demos a research agent that
          completes a 6-hour literature review in under 9 minutes. The talk closes with a call to
          rethink product surfaces: chat is the prototype, not the product.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Insights
    st.markdown("<div class='h-section'><span class='pill'>insights</span><h2>What stood out</h2></div>", unsafe_allow_html=True)
    i1, i2, i3 = st.columns(3)
    i1.markdown(
        """
        <div class="insight g-green">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <div class="ico">🟢</div><div class="count">4</div>
          </div>
          <h4>Action Items</h4>
          <ul>
            <li>Prototype an agent-first UI by Q3</li>
            <li>Benchmark planning on GAIA</li>
            <li>Spin up an evals team</li>
            <li>Publish memory architecture spec</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
    i2.markdown(
        """
        <div class="insight g-purple">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <div class="ico">🟣</div><div class="count">3</div>
          </div>
          <h4>Key Decisions</h4>
          <ul>
            <li>Adopt verifiable tool-use as default</li>
            <li>Move memory layer out of the model</li>
            <li>Open-source the eval harness</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
    i3.markdown(
        """
        <div class="insight g-orange">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <div class="ico">🟠</div><div class="count">5</div>
          </div>
          <h4>Open Questions</h4>
          <ul>
            <li>How do we price autonomous compute?</li>
            <li>What replaces the chat box?</li>
            <li>Who owns agent memory?</li>
            <li>Is RLHF still the right loop?</li>
            <li>How do we audit agent actions?</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Transcript
    st.markdown("<div class='h-section'><span class='pill'>transcript</span><h2>Full transcript</h2></div>", unsafe_allow_html=True)
    t1, t2 = st.columns([4, 1])
    t1.text_input("Search transcript", placeholder="🔍  Search the transcript…", label_visibility="collapsed", key="tsearch")
    t2.button("📋  Copy", use_container_width=True)
    st.markdown(
        """
        <div class="transcript">
          <div><span class="ts">00:00:04</span>  <span class="sp">Sarah:</span>  Good morning, Stanford. Let's talk about what changes when models stop being assistants and start being collaborators.</div>
          <div><span class="ts">00:00:31</span>  <span class="sp">Sarah:</span>  Three things broke open this year — long-horizon planning, persistent memory, and verifiable tool use.</div>
          <div><span class="ts">00:01:02</span>  <span class="sp">Sarah:</span>  I'm going to show you a research agent we built last month. It runs for six hours of human work in nine minutes.</div>
          <div><span class="ts">00:01:48</span>  <span class="sp">Sarah:</span>  The interesting part isn't the speed. It's that the agent <i>plans</i>, <i>verifies</i>, and <i>recovers</i>.</div>
          <div><span class="ts">00:02:21</span>  <span class="sp">Audience:</span>  How do you handle hallucinations during multi-step reasoning?</div>
          <div><span class="ts">00:02:38</span>  <span class="sp">Sarah:</span>  Great question. Every tool call returns a proof — a hash, a citation, a query trace. The model can't lie about what it did.</div>
          <div><span class="ts">00:03:14</span>  <span class="sp">Sarah:</span>  Memory is the second piece. We moved it out of the model and into a typed graph the agent reads and writes through.</div>
          <div><span class="ts">00:04:02</span>  <span class="sp">Sarah:</span>  And that means chat — the box with the cursor — is the prototype. It is not the product.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Chat
    st.markdown("<div class='h-section'><span class='pill'>chat</span><h2>Ask the video</h2></div>", unsafe_allow_html=True)

    chips = [
        ("✨ Main takeaways", "What are the main takeaways?"),
        ("📋 Meeting summary", "Give me a one-paragraph meeting summary."),
        ("🎯 Decisions made", "List every decision made in this video."),
        ("🚀 Next actions", "What are the concrete next actions?"),
    ]
    chip_cols = st.columns(len(chips))
    for col, (label, prompt) in zip(chip_cols, chips):
        if col.button(label, use_container_width=True, key=f"chip-{label}"):
            st.session_state.pending_prompt = prompt

    # Render messages
    chat_html = "<div style='margin-top:8px;'>"
    for m in st.session_state.messages:
        cls = "user" if m["role"] == "user" else "ai"
        chat_html += f"<div class='bubble {cls}'>{m['text']}</div>"
    chat_html += "</div>"
    st.markdown(chat_html, unsafe_allow_html=True)

    # Composer
    c_in, c_send = st.columns([5, 1])
    user_msg = c_in.text_input(
        "Message",
        value=st.session_state.pending_prompt,
        placeholder="Ask anything about this video…",
        label_visibility="collapsed",
        key="chat_input",
    )
    send = c_send.button("Send  →", use_container_width=True)

    if send and user_msg.strip():
        st.session_state.messages.append({"role": "user", "text": user_msg})
        # Mock AI reply
        reply = (
            "Here's what I found: the video frames AI agents as collaborators rather than tools — "
            "three breakthroughs (long-horizon planning, persistent memory, verifiable tool use), "
            "a 6-hour research workflow compressed to 9 minutes, and a closing argument that chat "
            "is a prototype surface, not the product."
        )
        st.session_state.messages.append({"role": "ai", "text": reply})
        st.session_state.pending_prompt = ""
        st.rerun()

else:
    # Placeholder when nothing analyzed yet
    st.markdown(
        """
        <div style="text-align:center; margin:60px auto; max-width:680px;" class="small">
          Drop a link above and press <span class="kbd">Analyze</span> to see the magic.
          <br/>Works with YouTube, Loom, Zoom recordings, MP4, MP3 and more.
        </div>
        """,
        unsafe_allow_html=True,
    )
