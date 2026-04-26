"""
AI Code Auto-Completer (Mini Version)
Main Streamlit application with a polished, modern UI.
"""

import streamlit as st
from model import predict_next_code, load_model
from utils import clean_input, format_suggestion, explain_suggestion, EXAMPLE_SNIPPETS

# ── Page Config ──────────────────────────────────────────────
st.set_page_config(
    page_title="AI Code Auto-Completer",
    page_icon="⚡",
    layout="centered",
)

# ── Custom CSS ───────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

    /* Global */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #1a1a2e 50%, #16213e 100%);
        font-family: 'Inter', sans-serif;
    }

    /* Header */
    .hero-title {
        text-align: center;
        font-size: 2.4rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00d2ff, #7b2ff7, #ff6fd8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .hero-sub {
        text-align: center;
        color: #94a3b8;
        font-size: 1rem;
        margin-top: 4px;
        margin-bottom: 28px;
    }

    /* Glass card */
    .glass-card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 16px;
        padding: 24px;
        backdrop-filter: blur(12px);
        margin-bottom: 20px;
    }

    /* Code output box */
    .code-output {
        background: #1e1e2e;
        border: 1px solid #313244;
        border-radius: 12px;
        padding: 16px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.88rem;
        color: #cdd6f4;
        white-space: pre-wrap;
        line-height: 1.7;
        overflow-x: auto;
    }

    /* Original code - dimmed */
    .code-output .old-code {
        color: #7f849c;
    }

    /* AI-generated suggestion - bright green with left border */
    .code-output .new-code {
        color: #a6e3a1;
        background: rgba(166, 227, 161, 0.06);
        border-left: 3px solid #a6e3a1;
        padding-left: 10px;
        display: block;
        margin-top: 4px;
    }

    /* Divider between old and new */
    .suggestion-divider {
        color: #585b70;
        font-size: 0.75rem;
        padding: 6px 0;
        display: block;
        border-top: 1px dashed #45475a;
        margin-top: 6px;
    }

    /* Badge */
    .badge {
        display: inline-block;
        background: linear-gradient(135deg, #7b2ff7, #00d2ff);
        color: white;
        font-size: 0.7rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 20px;
        margin-bottom: 8px;
        letter-spacing: 0.5px;
    }
    .badge-green {
        display: inline-block;
        background: linear-gradient(135deg, #40a02b, #a6e3a1);
        color: white;
        font-size: 0.7rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 20px;
        margin-bottom: 8px;
        letter-spacing: 0.5px;
    }

    /* Streamlit overrides */
    .stTextArea textarea {
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.88rem !important;
        background: #1e1e2e !important;
        color: #cdd6f4 !important;
        border: 1px solid #313244 !important;
        border-radius: 12px !important;
    }
    .stButton > button {
        background: linear-gradient(135deg, #7b2ff7, #00d2ff) !important;
        color: white !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.55rem 1.8rem !important;
        transition: transform 0.2s, box-shadow 0.2s !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(123,47,247,0.4) !important;
    }
    .stSelectbox > div > div {
        background: #1e1e2e !important;
        color: #cdd6f4 !important;
        border: 1px solid #313244 !important;
        border-radius: 10px !important;
    }
    div[data-testid="stSlider"] label { color: #94a3b8 !important; }

    /* Reason cards container */
    .reason-container {
        display: flex;
        flex-direction: column;
        gap: 12px;
        margin-top: 10px;
    }

    /* Individual reason card */
    .reason-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-left: 4px solid #7b2ff7;
        border-radius: 10px;
        padding: 14px 18px;
        transition: transform 0.2s, border-color 0.3s;
    }
    .reason-card:hover {
        transform: translateX(4px);
        border-left-color: #a6e3a1;
    }
    .reason-card .reason-icon {
        font-size: 1.3rem;
        margin-right: 8px;
        vertical-align: middle;
    }
    .reason-card .reason-title {
        font-weight: 700;
        color: #cdd6f4;
        font-size: 0.95rem;
        vertical-align: middle;
    }
    .reason-card .reason-detail {
        color: #94a3b8;
        font-size: 0.85rem;
        line-height: 1.65;
        margin-top: 6px;
    }
    .reason-card .reason-detail code {
        background: rgba(123, 47, 247, 0.2);
        color: #cba6f7;
        padding: 1px 6px;
        border-radius: 4px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.82rem;
    }

    /* How-it-works card (last card, different style) */
    .reason-card.how-it-works {
        border-left-color: #585b70;
        background: rgba(255, 255, 255, 0.02);
    }
    .reason-card.how-it-works .reason-detail {
        color: #7f849c;
        font-size: 0.8rem;
    }
</style>
""", unsafe_allow_html=True)

# ── Header ───────────────────────────────────────────────────
st.markdown('<p class="hero-title">⚡ AI Code Auto-Completer</p>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">Instant code suggestions powered by DistilGPT2 — 100% local & free</p>', unsafe_allow_html=True)

# ── Load model (with spinner on first load) ──────────────────
with st.spinner("🔄 Loading model (first time only)..."):
    load_model()

# ── Sidebar Settings ─────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    max_tokens = st.slider("Max tokens", 16, 128, 64, step=16)
    temperature = st.slider("Temperature", 0.1, 1.5, 0.7, step=0.1)

    st.markdown("---")
    st.markdown("### 📋 Example Snippets")
    selected_example = st.selectbox("Load an example:", ["— Select —"] + list(EXAMPLE_SNIPPETS.keys()))

    st.markdown("---")
    st.markdown(
        '<p style="color:#64748b;font-size:0.75rem;">'
        '💡 <strong style="color:#94a3b8;">Tip:</strong> Lower temperature = more predictable code. '
        'Higher = more creative/random.</p>',
        unsafe_allow_html=True,
    )

# ── Main Input ───────────────────────────────────────────────
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown('<span class="badge">INPUT</span>', unsafe_allow_html=True)

default_code = ""
if selected_example and selected_example != "— Select —":
    default_code = EXAMPLE_SNIPPETS[selected_example]

code_input = st.text_area(
    "Paste or type your code below:",
    value=default_code,
    height=180,
    placeholder="def hello_world():\n    print(",
)
st.markdown('</div>', unsafe_allow_html=True)

# ── Buttons ──────────────────────────────────────────────────
col1, col2, _ = st.columns([1, 1, 2])
with col1:
    generate = st.button("🚀 Generate", use_container_width=True)
with col2:
    regenerate = st.button("🔄 Regenerate", use_container_width=True)

# ── Generation Logic ─────────────────────────────────────────
if generate or regenerate:
    cleaned = clean_input(code_input)
    if not cleaned:
        st.warning("⚠️ Please enter some code first.")
    else:
        with st.spinner("✨ Generating suggestion..."):
            suggestion = predict_next_code(cleaned, max_new_tokens=max_tokens, temperature=temperature)

        if suggestion:
            # ── Show the suggestion clearly ──
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<span class="badge-green">✨ AI SUGGESTION</span>', unsafe_allow_html=True)

            # Escape HTML characters
            escaped_old = cleaned.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            escaped_new = suggestion.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

            html = f"""<div class="code-output"><span class="old-code">{escaped_old}</span>
<span class="suggestion-divider">── ✨ AI-generated code below ──</span>
<span class="new-code">{escaped_new}</span></div>"""
            st.markdown(html, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

            # ── Why This Suggestion? ──
            reasons = explain_suggestion(cleaned, suggestion)

            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<span class="badge">💡 WHY THIS SUGGESTION?</span>', unsafe_allow_html=True)

            cards_html = '<div class="reason-container">'
            for i, reason in enumerate(reasons):
                is_last = (i == len(reasons) - 1)
                extra_class = ' how-it-works' if is_last else ''
                cards_html += f'''
                <div class="reason-card{extra_class}">
                    <span class="reason-icon">{reason["icon"]}</span>
                    <span class="reason-title">{reason["title"]}</span>
                    <div class="reason-detail">{reason["detail"]}</div>
                </div>'''
            cards_html += '</div>'

            st.markdown(cards_html, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

            # Copy-friendly plain text
            with st.expander("📄 Copy full code (input + suggestion combined)"):
                st.code(format_suggestion(cleaned, suggestion), language="python")
        else:
            st.info("Model returned an empty suggestion. Try a different input or increase the max tokens.")

# ── Footer ───────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    '<p style="text-align:center;color:#64748b;font-size:0.8rem;">'
    'Built with DistilGPT2 &bull; Runs 100% locally &bull; No API keys needed</p>',
    unsafe_allow_html=True,
)
