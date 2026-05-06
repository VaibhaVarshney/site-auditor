import streamlit as st
import anthropic
import json
import re

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Site Auditor | Levvate",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0a0a0f;
    color: #e8e8f0;
}

.stApp { background-color: #0a0a0f; }

/* Hide Streamlit branding */
#MainMenu, footer, header { visibility: hidden; }

/* Hero */
.hero {
    text-align: center;
    padding: 3rem 1rem 2rem;
}
.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, #7c3aed22, #2563eb22);
    border: 1px solid #7c3aed55;
    color: #a78bfa;
    font-family: 'DM Sans', sans-serif;
    font-size: 0.75rem;
    font-weight: 500;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    padding: 0.35rem 1rem;
    border-radius: 999px;
    margin-bottom: 1.5rem;
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.2rem, 5vw, 3.8rem);
    font-weight: 800;
    line-height: 1.1;
    background: linear-gradient(135deg, #ffffff 0%, #a78bfa 50%, #60a5fa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 1rem;
}
.hero p {
    color: #9090b0;
    font-size: 1.05rem;
    font-weight: 300;
    max-width: 520px;
    margin: 0 auto 2.5rem;
    line-height: 1.7;
}

/* Input box */
.stTextInput > div > div > input {
    background: #12121e !important;
    border: 1px solid #2a2a40 !important;
    border-radius: 12px !important;
    color: #e8e8f0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.85rem 1.2rem !important;
    transition: border-color 0.2s;
}
.stTextInput > div > div > input:focus {
    border-color: #7c3aed !important;
    box-shadow: 0 0 0 3px #7c3aed22 !important;
}
.stTextInput > div > div > input::placeholder { color: #505070 !important; }

/* Button */
.stButton > button {
    background: linear-gradient(135deg, #7c3aed, #2563eb) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.03em !important;
    padding: 0.75rem 2rem !important;
    width: 100% !important;
    transition: opacity 0.2s, transform 0.15s !important;
}
.stButton > button:hover {
    opacity: 0.9 !important;
    transform: translateY(-1px) !important;
}

/* Score card */
.score-card {
    background: linear-gradient(135deg, #12121e, #1a1a2e);
    border: 1px solid #2a2a40;
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
    margin-bottom: 1.5rem;
}
.score-number {
    font-family: 'Syne', sans-serif;
    font-size: 5rem;
    font-weight: 800;
    line-height: 1;
    background: linear-gradient(135deg, #a78bfa, #60a5fa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.score-label {
    color: #9090b0;
    font-size: 0.85rem;
    font-weight: 500;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-top: 0.5rem;
}
.score-summary {
    color: #c0c0d8;
    font-size: 0.95rem;
    margin-top: 1rem;
    line-height: 1.6;
}

/* Category card */
.cat-card {
    background: #12121e;
    border: 1px solid #1e1e32;
    border-radius: 16px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
    transition: border-color 0.2s;
}
.cat-card:hover { border-color: #7c3aed44; }
.cat-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.8rem;
}
.cat-name {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1rem;
    color: #e8e8f0;
}
.cat-score {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1.1rem;
    padding: 0.2rem 0.7rem;
    border-radius: 8px;
}
.score-high { background: #05472a; color: #4ade80; }
.score-mid  { background: #3d2c00; color: #fbbf24; }
.score-low  { background: #3b0a0a; color: #f87171; }

.progress-bar-bg {
    background: #1e1e32;
    border-radius: 999px;
    height: 6px;
    margin-bottom: 0.9rem;
    overflow: hidden;
}
.progress-bar-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #7c3aed, #2563eb);
}
.cat-finding {
    color: #9090b0;
    font-size: 0.88rem;
    line-height: 1.6;
    margin: 0;
}

/* Quick wins */
.wins-card {
    background: linear-gradient(135deg, #0d1f0d, #0a1a2e);
    border: 1px solid #1a3a1a;
    border-radius: 16px;
    padding: 1.6rem;
    margin-top: 1rem;
}
.wins-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1.1rem;
    color: #4ade80;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.win-item {
    display: flex;
    gap: 0.75rem;
    align-items: flex-start;
    margin-bottom: 0.75rem;
    color: #c0d8c0;
    font-size: 0.9rem;
    line-height: 1.5;
}
.win-num {
    background: #4ade8022;
    color: #4ade80;
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.75rem;
    width: 22px;
    height: 22px;
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    margin-top: 1px;
}

/* Divider */
.divider {
    border: none;
    border-top: 1px solid #1e1e32;
    margin: 2rem 0;
}

/* Spinner override */
.stSpinner > div { border-top-color: #7c3aed !important; }
</style>
""", unsafe_allow_html=True)


# ── Hero Section ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">⚡ Powered by Claude AI</div>
    <h1>Free Site Assessment</h1>
    <p>Paste any website URL and get a detailed AI-powered audit in seconds — covering design, SEO, performance, and conversions.</p>
</div>
""", unsafe_allow_html=True)


# ── Input ──────────────────────────────────────────────────────────────────────
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    url = st.text_input(
        "", placeholder="https://yourwebsite.com", label_visibility="collapsed")
    run = st.button("🔍  Generate Site Audit", use_container_width=True)


# ── Audit Logic ────────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """You are an elite web strategist and conversion optimization expert. 
You analyze websites and produce structured, actionable site audits for a web agency's sales team.

When given a URL, use web search to research the actual site, then return ONLY a valid JSON object 
(no markdown, no explanation, no preamble) with this exact structure:

{
  "overall_score": <integer 0-100>,
  "summary": "<2-3 sentence executive summary of the site's biggest opportunities>",
  "categories": [
    {
      "name": "Design & UX",
      "emoji": "🎨",
      "score": <0-100>,
      "finding": "<2-3 specific, honest observations about the site's design and user experience>"
    },
    {
      "name": "SEO",
      "emoji": "🔎",
      "score": <0-100>,
      "finding": "<2-3 specific observations about meta tags, headings, keywords, structure>"
    },
    {
      "name": "Performance",
      "emoji": "⚡",
      "score": <0-100>,
      "finding": "<2-3 observations about page speed signals, image optimization, scripts>"
    },
    {
      "name": "Conversion Optimization",
      "emoji": "💰",
      "score": <0-100>,
      "finding": "<2-3 observations about CTAs, trust signals, lead capture, value proposition>"
    },
    {
      "name": "Mobile Experience",
      "emoji": "📱",
      "score": <0-100>,
      "finding": "<2-3 observations about mobile responsiveness and mobile UX>"
    },
    {
      "name": "Content Quality",
      "emoji": "✍️",
      "score": <0-100>,
      "finding": "<2-3 observations about messaging clarity, copywriting, content strategy>"
    }
  ],
  "quick_wins": [
    "<Specific, actionable fix #1 they can implement immediately>",
    "<Specific, actionable fix #2>",
    "<Specific, actionable fix #3>"
  ]
}

Be specific to the actual website. Do not use generic advice. Reference real elements you observe."""


def score_class(s):
    if s >= 70:
        return "score-high"
    if s >= 45:
        return "score-mid"
    return "score-low"


def run_audit(url: str):
    client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2000,
        tools=[{"type": "web_search_20250305", "name": "web_search"}],
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Audit this website: {url}"}],
    )

    # Extract text from response
    full_text = ""
    for block in response.content:
        if hasattr(block, "text"):
            full_text += block.text

    # If model used tools and needs another turn
    if response.stop_reason == "tool_use":
        # Continue conversation with tool results already handled by API
        # Just re-run without tools to get the final JSON
        messages = [
            {"role": "user", "content": f"Audit this website: {url}"},
            {"role": "assistant", "content": response.content},
            {"role": "user", "content": "Now provide the final JSON audit based on your research."}
        ]
        response2 = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=2000,
            system=SYSTEM_PROMPT,
            messages=messages,
        )
        for block in response2.content:
            if hasattr(block, "text"):
                full_text += block.text

    # Parse JSON
    json_match = re.search(r'\{[\s\S]*\}', full_text)
    if not json_match:
        raise ValueError("No JSON found in response")
    return json.loads(json_match.group())


# ── Render Results ─────────────────────────────────────────────────────────────
if run and url:
    if not url.startswith("http"):
        url = "https://" + url

    with st.spinner("Analyzing site — this takes 20–40 seconds..."):
        try:
            audit = run_audit(url)
        except Exception as e:
            st.error(f"Something went wrong: {e}")
            st.stop()

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    # ── Score Card
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"""
        <div class="score-card">
            <div class="score-number">{audit['overall_score']}</div>
            <div class="score-label">Overall Site Score / 100</div>
            <div class="score-summary">{audit['summary']}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Categories
    col_left, col_right = st.columns(2)
    cats = audit.get("categories", [])

    for i, cat in enumerate(cats):
        col = col_left if i % 2 == 0 else col_right
        sc = cat["score"]
        cls = score_class(sc)
        pct = sc
        with col:
            st.markdown(f"""
            <div class="cat-card">
                <div class="cat-header">
                    <div class="cat-name">{cat['emoji']} {cat['name']}</div>
                    <div class="cat-score {cls}">{sc}/100</div>
                </div>
                <div class="progress-bar-bg">
                    <div class="progress-bar-fill" style="width:{pct}%"></div>
                </div>
                <p class="cat-finding">{cat['finding']}</p>
            </div>
            """, unsafe_allow_html=True)

    # ── Quick Wins
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 4, 1])
    with col2:
        wins_html = "".join([
            f'<div class="win-item"><div class="win-num">{i+1}</div><div>{w}</div></div>'
            for i, w in enumerate(audit.get("quick_wins", []))
        ])
        st.markdown(f"""
        <div class="wins-card">
            <div class="wins-title">⚡ Quick Wins — Highest Impact Fixes</div>
            {wins_html}
        </div>
        """, unsafe_allow_html=True)

    # ── CTA
    st.markdown("<br><br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="text-align:center; padding: 2rem; background: #12121e; border: 1px solid #2a2a40; border-radius: 20px;">
            <div style="font-family:'Syne',sans-serif; font-size:1.4rem; font-weight:800; color:#e8e8f0; margin-bottom:0.5rem;">
                Ready to fix these issues?
            </div>
            <div style="color:#9090b0; font-size:0.9rem; margin-bottom:1.2rem;">
                Levvate builds high-converting websites that drive real growth.
            </div>
            <div style="display:inline-block; background: linear-gradient(135deg, #7c3aed, #2563eb); color:white; font-family:'Syne',sans-serif; font-weight:600; padding: 0.7rem 1.8rem; border-radius:10px; font-size:0.95rem;">
                Book a Free Strategy Call →
            </div>
        </div>
        """, unsafe_allow_html=True)

elif run and not url:
    st.warning("Please enter a website URL first.")
