import streamlit as st
from agent import run_agent
 
st.set_page_config(
    page_title="Electronics Showroom AI",
    page_icon="🛒",
    layout="wide"
)
 

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');
 
/* ── Root palette ── */
:root {
    --bg:         #0d0f14;
    --surface:    #161920;
    --surface2:   #1e2230;
    --border:     #2a2f42;
    --accent:     #f97316;
    --accent2:    #fb923c;
    --text:       #e8eaf0;
    --muted:      #7b80a0;
    --glow:       rgba(249,115,22,0.25);
}
 
/* ── Page background ── */
.stApp {
    background: var(--bg);
    font-family: 'DM Sans', sans-serif;
    color: var(--text);
}
 
/* ── Hide default Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 3rem 4rem; max-width: 860px; margin: auto; }
 
/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3rem 1rem 2rem;
    margin-bottom: 2rem;
}
.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, #1e2230, #2a2f42);
    border: 1px solid var(--border);
    border-radius: 999px;
    padding: 0.3rem 1rem;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 1.2rem;
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    line-height: 1.1;
    background: linear-gradient(135deg, #f97316 0%, #fb923c 50%, #fbbf24 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0 0 0.6rem;
}
.hero p {
    color: var(--muted);
    font-size: 1rem;
    font-weight: 300;
    margin: 0;
}
 
/* ── Divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--border), transparent);
    margin: 1.5rem 0;
}
 
/* ── Input card ── */
.input-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.6rem 1.8rem;
    margin-bottom: 1.4rem;
    box-shadow: 0 4px 30px rgba(0,0,0,0.4);
}
.input-card label {
    font-family: 'Syne', sans-serif !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    color: var(--muted) !important;
    margin-bottom: 0.5rem !important;
}
 
/* ── Text input ── */
.stTextInput > div > div > input {
    background: var(--surface2) !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.97rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s, box-shadow 0.2s;
}
.stTextInput > div > div > input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px var(--glow) !important;
    outline: none !important;
}
.stTextInput > div > div > input::placeholder { color: var(--muted) !important; }
 
/* ── Button ── */
.stButton > button {
    background: linear-gradient(135deg, var(--accent), var(--accent2)) !important;
    color: #0d0f14 !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.05em !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.65rem 2rem !important;
    width: 100% !important;
    transition: opacity 0.2s, transform 0.15s, box-shadow 0.2s;
    box-shadow: 0 4px 18px var(--glow) !important;
}
.stButton > button:hover {
    opacity: 0.9 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 24px var(--glow) !important;
}
.stButton > button:active { transform: translateY(0) !important; }
 
/* ── Quick-chip row ── */
.chips {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-top: 1rem;
}
.chip {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 999px;
    padding: 0.3rem 0.85rem;
    font-size: 0.78rem;
    color: var(--muted);
    cursor: default;
    transition: border-color 0.2s, color 0.2s;
}
.chip:hover { border-color: var(--accent); color: var(--accent); }
 
/* ── Response card ── */
.response-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 16px;
    padding: 1.6rem 1.8rem;
    margin-top: 1.4rem;
    animation: fadeSlide 0.35s ease;
    box-shadow: 0 4px 30px rgba(0,0,0,0.4);
}
.response-header {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 1rem;
}
.response-header span {
    font-family: 'Syne', sans-serif;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--accent);
}
.response-body {
    font-size: 0.97rem;
    line-height: 1.75;
    color: var(--text);
    white-space: pre-wrap;
}
 
/* ── Spinner tweak ── */
.stSpinner > div { border-top-color: var(--accent) !important; }
 
@keyframes fadeSlide {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}
</style>
""", unsafe_allow_html=True)
 
# ── Hero ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">⚡ AI-Powered Assistant</div>
    <h1>Electronics Showroom</h1>
    <p>Ask about products, pricing, warranties, and live stock — instantly.</p>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)
 
# ── Input card ──────────────────────────────────────────────────────────────
st.markdown('<div class="input-card">', unsafe_allow_html=True)
 
query = st.text_input(
    "Your question",
    placeholder="e.g. Show all laptops under ₹60,000…",
    label_visibility="visible"
)
 
st.markdown("""
<div class="chips">
    <span class="chip">📺 Show TVs</span>
    <span class="chip">💻 Show Laptops</span>
    <span class="chip">📱 Check iPhone stock</span>
    <span class="chip">🔧 Warranty info</span>
    <span class="chip">💰 Best deals</span>
</div>
""", unsafe_allow_html=True)
 
st.markdown('</div>', unsafe_allow_html=True)  # close input-card
 
send = st.button("Send →")
 
# ── Response ─────────────────────────────────────────────────────────────────
if send:
    if not query.strip():
        st.warning("Please enter a question first.")
    else:
        with st.spinner("Thinking…"):
            answer = run_agent(query)
 
        st.markdown(f"""
<div class="response-card">
    <div class="response-header">
        <span>🤖 &nbsp;AI Response</span>
    </div>
    <div class="response-body">{answer}</div>
</div>
""", unsafe_allow_html=True)
 