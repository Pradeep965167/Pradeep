import streamlit as st
import base64

with open("photo.jpg", "rb") as f:
    img_b64 = base64.b64encode(f.read()).decode()

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Pradeep Kumar Yadav",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=DM+Sans:wght@300;400;500&display=swap');

:root {
    --navy:   #0d1b2a;
    --slate:  #1b2c3e;
    --gold:   #c9a84c;
    --light:  #f4f1eb;
    --muted:  #8a9bb0;
    --white:  #ffffff;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--light);
    color: var(--navy);
}
h1,h2,h3,h4 { font-family: 'Playfair Display', serif; }

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* ── HERO ── */
.hero {
    background: linear-gradient(135deg, var(--navy) 60%, var(--slate) 100%);
    color: var(--white);
    padding: 80px 60px 60px;
    display: flex;
    align-items: center;
    gap: 60px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute; top: -80px; right: -80px;
    width: 320px; height: 320px;
    border-radius: 50%;
    background: rgba(201,168,76,0.08);
    pointer-events: none;
}
.avatar-ring {
    width: 160px; height: 160px;
    border-radius: 50%;
    border: 4px solid var(--gold);
    overflow: hidden;
    flex-shrink: 0;
    background: var(--slate);
    display: flex; align-items: center; justify-content: center;
    font-size: 72px;
}
.hero-text h1 { font-size: 3rem; margin: 0 0 4px; color: var(--white); }
.hero-text .role {
    color: var(--gold);
    font-family: 'DM Sans', sans-serif;
    font-weight: 500;
    font-size: 1.1rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 16px;
}
.hero-text .tagline {
    color: var(--muted);
    font-size: 1rem;
    max-width: 480px;
    line-height: 1.7;
}

/* ── CONTENT AREA ── */
.content { padding: 50px 60px; }

/* ── SECTION TITLE ── */
.section-title { font-size: 1.8rem; color: var(--navy); margin: 0 0 8px; }
.section-line {
    width: 48px; height: 3px;
    background: var(--gold);
    margin-bottom: 36px;
    border-radius: 2px;
}

/* ── INFO GRID ── */
.info-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
    gap: 20px;
    margin-bottom: 20px;
}
.info-card {
    background: var(--white);
    border: 1px solid #e8e2d6;
    border-radius: 10px;
    padding: 24px;
    box-shadow: 0 2px 12px rgba(13,27,42,.04);
}
.info-label {
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: var(--muted);
    margin-bottom: 6px;
}
.info-value { font-size: 1.05rem; font-weight: 500; color: var(--navy); }

/* ── SKILL BARS ── */
.skill-row { margin-bottom: 18px; }
.skill-header { display: flex; justify-content: space-between; margin-bottom: 6px; }
.skill-name { font-weight: 500; font-size: 0.95rem; }
.skill-pct  { color: var(--gold); font-weight: 600; font-size: 0.9rem; }
.skill-track { background: #e8e2d6; border-radius: 4px; height: 7px; overflow: hidden; }
.skill-fill {
    height: 100%;
    background: linear-gradient(90deg, var(--navy), var(--gold));
    border-radius: 4px;
}

/* ── TIMELINE ── */
.timeline { position: relative; padding-left: 32px; }
.timeline::before {
    content: '';
    position: absolute; left: 10px; top: 8px; bottom: 8px;
    width: 2px; background: #e8e2d6;
}
.tl-item { position: relative; margin-bottom: 36px; }
.tl-dot {
    position: absolute; left: -27px; top: 6px;
    width: 14px; height: 14px;
    border-radius: 50%;
    background: var(--gold);
    border: 3px solid var(--light);
    box-shadow: 0 0 0 2px var(--gold);
}
.tl-year {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: var(--gold);
    font-weight: 600;
    margin-bottom: 4px;
}
.tl-title { font-size: 1.05rem; font-weight: 600; margin-bottom: 2px; }
.tl-sub   { color: var(--muted); font-size: 0.9rem; margin-bottom: 6px; }
.tl-desc  { font-size: 0.92rem; line-height: 1.65; color: #4a5568; }

/* ── PROJECT CARDS ── */
.proj-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 24px;
}
.proj-card {
    background: var(--white);
    border: 1px solid #e8e2d6;
    border-radius: 12px;
    padding: 28px;
    box-shadow: 0 2px 12px rgba(13,27,42,.04);
    transition: transform .2s, box-shadow .2s;
}
.proj-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 28px rgba(13,27,42,.1);
}
.proj-icon  { font-size: 2rem; margin-bottom: 14px; }
.proj-title { font-size: 1.1rem; font-weight: 700; margin-bottom: 8px; }
.proj-desc  { font-size: 0.9rem; color: #4a5568; line-height: 1.6; margin-bottom: 16px; }
.proj-tags  { display: flex; flex-wrap: wrap; gap: 6px; }
.tag {
    background: #eef2f7;
    color: var(--navy);
    font-size: 0.75rem;
    padding: 4px 10px;
    border-radius: 20px;
    font-weight: 500;
}

/* ── CONTACT ── */
.contact-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
    gap: 20px;
}
.contact-card {
    display: flex;
    align-items: center;
    gap: 18px;
    background: var(--white);
    border: 1px solid #e8e2d6;
    border-radius: 10px;
    padding: 22px 24px;
    text-decoration: none;
    color: var(--navy);
    transition: border-color .2s, transform .2s;
}
.contact-card:hover { border-color: var(--gold); transform: translateY(-2px); }
.contact-icon  { font-size: 1.8rem; }
.contact-label { font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1px; color: var(--muted); }
.contact-value { font-weight: 500; font-size: 0.95rem; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  DATA — Edit to personalise
# ══════════════════════════════════════════════════════════════════════════════

NAME         = "Pradeep Kumar Yadav"
ROLE         = "B.Tech CSE Student | Fresher"
TAGLINE      = "Passionate Computer Science student with strong foundations in Python, Data Analysis, and Machine Learning. Actively seeking opportunities to grow and contribute."
AGE          = "22"
LOCATION     = "Uttar Pradesh, India"
NATIONALITY  = "Indian"
LANGUAGES    = "English, Hindi, Bhojpuri"
AVAILABILITY = "Open to Opportunities"
EMAIL        = "pradeepya9651@gmail.com"
GITHUB       = "github.com/Pradeep965167"
PHONE        = "+91 9794355765"
LINKEDIN     = "https://www.linkedin.com/in/pradeep-yadav-317a66376/"   # update with your real LinkedIn

SKILLS = [
    ("Python",           92),
    ("Data Analysis",    85),
    ("Machine Learning", 78),
    ("OOPS (Java)",      70),
    ("SQL",              88),
    ("Data Structures",  85),
]

EDUCATION = [
    {
        "year":  "2023 – 2027",
        "title": "B.Tech in Computer Science & Engineering",
        "place": "KIIT University",
        "desc":  "Foundation in algorithms, databases, and software engineering. Active member of the coding club.",
    },
]

PROJECTS = [
    {
        "icon":  "📈",
        "title": "Stock AI Agent",
        "desc":  "An AI-powered agent that analyzes real-time stock market data, identifies trends, and suggests buy/sell signals using technical indicators and LLM-based reasoning.",
        "tags":  ["Python", "LangChain", "yFinance", "Streamlit"],
    },
    {
        "icon":  "🟥",
        "title": "Rubik's Cube Solver",
        "desc":  "A program that solves any scrambled Rubik's Cube configuration using Kociemba's two-phase algorithm, with step-by-step move visualization.",
        "tags":  ["Python", "Kociemba", "OpenCV", "NumPy"],
    },
    {
        "icon":  "🧠",
        "title": "RAG Chatbot with Local LLM",
        "desc":  "A Retrieval-Augmented Generation chatbot that runs entirely offline using a local LLM. Upload any PDF and chat with it — no internet or API key needed.",
        "tags":  ["Python", "Ollama", "LangChain", "FAISS", "Streamlit"],
    },
]

CONTACT = [
    {"icon": "✉️", "label": "Email",    "value": EMAIL,    "href": f"mailto:{EMAIL}"},
    {"icon": "💼", "label": "LinkedIn", "value": LINKEDIN,  "href": "https://linkedin.com"},
    {"icon": "🐙", "label": "GitHub",   "value": GITHUB,   "href": "https://github.com/Pradeep965167"},
    {"icon": "📞", "label": "Phone",    "value": PHONE,    "href": f"tel:{PHONE.replace(' ','')}"},
]


# ══════════════════════════════════════════════════════════════════════════════
#  HERO
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(f"""
<div class="hero">
  <div class="avatar-ring">
    <img src="data:image/jpeg;base64,{img_b64}" style="width:100%;height:100%;object-fit:cover;border-radius:50%;">
  </div>
  <div class="hero-text">
    <div class="role">{ROLE}</div>
    <h1>{NAME}</h1>
    <div class="tagline">{TAGLINE}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  TABS  (4 tabs — Experience removed)
# ══════════════════════════════════════════════════════════════════════════════
tabs = ["Personal Info & Contact", "Skills", "Education", "Projects"]

selected = st.radio(
    label="",
    options=tabs,
    horizontal=True,
    label_visibility="collapsed",
)

st.markdown('<div class="content">', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  PERSONAL INFO + CONTACT  (combined in one tab)
# ══════════════════════════════════════════════════════════════════════════════
if selected == "Personal Info & Contact":

    st.markdown('<h2 class="section-title">Personal Info</h2><div class="section-line"></div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="info-grid">
      <div class="info-card"><div class="info-label">Full Name</div><div class="info-value">{NAME}</div></div>
      <div class="info-card"><div class="info-label">Age</div><div class="info-value">{AGE} years</div></div>
      <div class="info-card"><div class="info-label">Location</div><div class="info-value">{LOCATION}</div></div>
      <div class="info-card"><div class="info-label">Nationality</div><div class="info-value">{NATIONALITY}</div></div>
      <div class="info-card"><div class="info-label">Languages</div><div class="info-value">{LANGUAGES}</div></div>
      <div class="info-card"><div class="info-label">Status</div><div class="info-value">{AVAILABILITY}</div></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<h2 class="section-title">Contact</h2><div class="section-line"></div>', unsafe_allow_html=True)
    st.markdown('<div class="contact-grid">', unsafe_allow_html=True)
    for c in CONTACT:
        st.markdown(f"""
        <a class="contact-card" href="{c['href']}" target="_blank">
          <div class="contact-icon">{c['icon']}</div>
          <div>
            <div class="contact-label">{c['label']}</div>
            <div class="contact-value">{c['value']}</div>
          </div>
        </a>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### Send a Message")
    with st.form("contact_form"):
        name_input  = st.text_input("Your Name")
        email_input = st.text_input("Your Email")
        msg_input   = st.text_area("Message", height=130)
        submitted   = st.form_submit_button("Send Message")
        if submitted and name_input and msg_input:
            st.success(f"Thanks {name_input}! Your message has been received.")

# ══════════════════════════════════════════════════════════════════════════════
#  SKILLS
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "Skills":
    st.markdown('<h2 class="section-title">Skills</h2><div class="section-line"></div>', unsafe_allow_html=True)
    for skill, pct in SKILLS:
        st.markdown(f"""
        <div class="skill-row">
          <div class="skill-header">
            <span class="skill-name">{skill}</span>
            <span class="skill-pct">{pct}%</span>
          </div>
          <div class="skill-track">
            <div class="skill-fill" style="width:{pct}%"></div>
          </div>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  EDUCATION
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "Education":
    st.markdown('<h2 class="section-title">Education</h2><div class="section-line"></div>', unsafe_allow_html=True)
    st.markdown('<div class="timeline">', unsafe_allow_html=True)
    for edu in EDUCATION:
        st.markdown(f"""
        <div class="tl-item">
          <div class="tl-dot"></div>
          <div class="tl-year">{edu['year']}</div>
          <div class="tl-title">{edu['title']}</div>
          <div class="tl-sub">{edu['place']}</div>
          <div class="tl-desc">{edu['desc']}</div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  PROJECTS
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "Projects":
    st.markdown('<h2 class="section-title">Projects & Portfolio</h2><div class="section-line"></div>', unsafe_allow_html=True)
    st.markdown('<div class="proj-grid">', unsafe_allow_html=True)
    for p in PROJECTS:
        tags_html = "".join(f'<span class="tag">{t}</span>' for t in p["tags"])
        st.markdown(f"""
        <div class="proj-card">
          <div class="proj-icon">{p['icon']}</div>
          <div class="proj-title">{p['title']}</div>
          <div class="proj-desc">{p['desc']}</div>
          <div class="proj-tags">{tags_html}</div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)