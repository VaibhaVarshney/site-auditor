# 🔍 AI Site Auditor — Levvate

An AI-powered website audit tool built with Streamlit + Claude AI.  
Paste any URL → get a full structured site assessment in seconds.

---

## What It Does

- Analyzes any website using Claude AI + live web search
- Scores 6 categories: Design, SEO, Performance, Conversions, Mobile, Content
- Generates an overall score out of 100
- Highlights top 3 quick wins (actionable fixes)
- Clean, professional UI styled for agency use

---

## Run Locally

### 1. Clone / download the files
```
site_auditor/
├── app.py
├── requirements.txt
└── README.md
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your API key
Create a file at `.streamlit/secrets.toml`:
```toml
ANTHROPIC_API_KEY = "sk-ant-your-key-here"
```

### 4. Run the app
```bash
streamlit run app.py
```

---

## Deploy to Streamlit Cloud (Free, Public URL)

1. Push the project to a **GitHub repo** (can be private)
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in
3. Click **New app** → select your repo → set `app.py` as the main file
4. Under **Advanced settings → Secrets**, paste:
   ```toml
   ANTHROPIC_API_KEY = "sk-ant-your-key-here"
   ```
5. Click **Deploy** — you'll get a public URL like:
   ```
   https://your-name-site-auditor-app-xxxx.streamlit.app
   ```

Share that link in your application email! ✅

---

## Tech Stack

| Layer | Tool |
|---|---|
| UI + Backend | Streamlit (Python) |
| AI Model | Claude Sonnet 4 (Anthropic) |
| Web Research | Anthropic Web Search Tool |
| Deployment | Streamlit Cloud (free) |

---

Built as a prototype for the Levvate AI Automation & Web Development Intern role.
