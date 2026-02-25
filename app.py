import streamlit as st
from datetime import datetime, date, timedelta
import json
import random

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Shlok's Birthday World 🎂",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Pacifico&family=Nunito:wght@400;600;700;800;900&family=Caveat:wght@600;700&display=swap');

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
}

/* ── Background ── */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    min-height: 100vh;
}

/* ── Hide streamlit default elements ── */
#MainMenu, footer, header {visibility: hidden;}
.block-container {padding-top: 1rem; padding-bottom: 2rem;}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    border-right: 2px solid #e94560;
}
[data-testid="stSidebar"] .stRadio label {
    color: #fff !important;
    font-family: 'Nunito', sans-serif;
    font-weight: 700;
    font-size: 1rem;
}

/* ── Hero Section ── */
.hero-container {
    text-align: center;
    padding: 2rem 1rem 1rem;
    position: relative;
}
.hero-title {
    font-family: 'Pacifico', cursive;
    font-size: clamp(2.5rem, 6vw, 5rem);
    background: linear-gradient(90deg, #f9d423, #ff4e50, #fc5c7d, #6a82fb);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.2;
    margin-bottom: 0.5rem;
    animation: shimmer 3s infinite;
    background-size: 200% auto;
}
@keyframes shimmer {
    0% {background-position: 0% center;}
    50% {background-position: 100% center;}
    100% {background-position: 0% center;}
}
.hero-subtitle {
    font-family: 'Caveat', cursive;
    font-size: 1.8rem;
    color: #ffd700;
    margin-bottom: 1rem;
}
.stars-rain {
    font-size: 1.5rem;
    letter-spacing: 0.5rem;
}

/* ── Cards ── */
.card {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 20px;
    padding: 1.8rem;
    margin-bottom: 1.5rem;
    backdrop-filter: blur(12px);
    transition: transform 0.3s, box-shadow 0.3s;
}
.card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 40px rgba(233, 69, 96, 0.3);
}

/* ── Section Titles ── */
.section-title {
    font-family: 'Pacifico', cursive;
    font-size: 2rem;
    text-align: center;
    margin-bottom: 1.5rem;
    color: #ffd700;
    text-shadow: 0 0 30px rgba(255,215,0,0.5);
}

/* ── Countdown ── */
.countdown-container {
    display: flex;
    justify-content: center;
    gap: 1.5rem;
    flex-wrap: wrap;
    padding: 1rem 0;
}
.countdown-box {
    background: linear-gradient(135deg, #e94560, #6a82fb);
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    text-align: center;
    min-width: 100px;
    box-shadow: 0 8px 32px rgba(233, 69, 96, 0.4);
}
.countdown-number {
    font-family: 'Pacifico', cursive;
    font-size: 3rem;
    color: #fff;
    display: block;
    line-height: 1;
}
.countdown-label {
    font-size: 0.85rem;
    color: rgba(255,255,255,0.85);
    text-transform: uppercase;
    letter-spacing: 2px;
    font-weight: 700;
    margin-top: 0.3rem;
}

/* ── Message Cards ── */
.msg-card {
    border-radius: 20px;
    padding: 1.8rem;
    margin-bottom: 1.2rem;
    position: relative;
    overflow: hidden;
}
.msg-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 6px; height: 100%;
}
.msg-sister {
    background: linear-gradient(135deg, rgba(252,92,125,0.15), rgba(106,130,251,0.1));
    border: 1px solid rgba(252,92,125,0.3);
}
.msg-sister::before { background: linear-gradient(180deg, #fc5c7d, #6a82fb); }
.msg-mom {
    background: linear-gradient(135deg, rgba(255,107,107,0.15), rgba(255,230,109,0.1));
    border: 1px solid rgba(255,107,107,0.3);
}
.msg-mom::before { background: linear-gradient(180deg, #ff6b6b, #ffd93d); }
.msg-dad {
    background: linear-gradient(135deg, rgba(79,172,254,0.15), rgba(0,242,254,0.1));
    border: 1px solid rgba(79,172,254,0.3);
}
.msg-dad::before { background: linear-gradient(180deg, #4facfe, #00f2fe); }

.msg-author {
    font-family: 'Caveat', cursive;
    font-size: 1.4rem;
    font-weight: 700;
    margin-bottom: 0.8rem;
}
.msg-text {
    color: rgba(255,255,255,0.88);
    font-size: 1.05rem;
    line-height: 1.8;
}

/* ── Tracker ── */
.tracker-item {
    display: flex;
    align-items: center;
    gap: 1rem;
    background: rgba(255,255,255,0.05);
    border-radius: 12px;
    padding: 0.8rem 1.2rem;
    margin-bottom: 0.7rem;
    border: 1px solid rgba(255,255,255,0.08);
}
.tracker-emoji { font-size: 1.5rem; }
.tracker-name { color: #fff; font-weight: 700; flex: 1; }
.tracker-points {
    background: linear-gradient(90deg, #e94560, #fc5c7d);
    color: #fff;
    border-radius: 20px;
    padding: 0.2rem 0.8rem;
    font-size: 0.85rem;
    font-weight: 800;
}

/* ── Motivation ── */
.quote-card {
    background: linear-gradient(135deg, rgba(249,212,35,0.12), rgba(255,78,80,0.08));
    border: 1px solid rgba(249,212,35,0.25);
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
    margin-bottom: 1.5rem;
}
.quote-text {
    font-family: 'Caveat', cursive;
    font-size: 1.8rem;
    color: #ffd700;
    line-height: 1.5;
    margin-bottom: 0.5rem;
}
.quote-author {
    color: rgba(255,255,255,0.6);
    font-size: 0.9rem;
    font-style: italic;
}

/* ── Treasure Hunt ── */
.clue-box {
    background: linear-gradient(135deg, rgba(72,52,212,0.3), rgba(232,69,96,0.2));
    border: 2px dashed rgba(255,215,0,0.4);
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
    position: relative;
}
.clue-number {
    font-family: 'Pacifico', cursive;
    font-size: 1rem;
    color: #ffd700;
    display: block;
    margin-bottom: 0.5rem;
}
.clue-text {
    font-family: 'Caveat', cursive;
    font-size: 1.6rem;
    color: #fff;
    line-height: 1.5;
}
.answer-reveal {
    background: linear-gradient(135deg, #11998e, #38ef7d);
    color: #0a2a0a;
    border-radius: 12px;
    padding: 1rem;
    margin-top: 1rem;
    font-weight: 800;
    font-size: 1.1rem;
}

/* ── Milestone ── */
.milestone-item {
    display: flex;
    gap: 1rem;
    align-items: flex-start;
    padding: 1rem;
    border-left: 3px solid #e94560;
    margin-bottom: 1rem;
    background: rgba(233,69,96,0.06);
    border-radius: 0 12px 12px 0;
}
.milestone-emoji { font-size: 2rem; }
.milestone-text { color: rgba(255,255,255,0.88); line-height: 1.6; }
.milestone-title { color: #ffd700; font-weight: 800; margin-bottom: 0.2rem; }

/* ── Gift Reveal ── */
.gift-wrap {
    background: linear-gradient(135deg, #fc5c7d, #6a82fb);
    border-radius: 24px;
    padding: 2.5rem;
    text-align: center;
    cursor: pointer;
    transition: transform 0.3s;
}
.gift-wrap:hover { transform: scale(1.03); }

/* ── Badge ── */
.badge-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 1rem;
    justify-content: center;
}
.badge {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 16px;
    padding: 1rem;
    text-align: center;
    width: 120px;
    transition: transform 0.2s;
}
.badge:hover { transform: scale(1.08); }
.badge-emoji { font-size: 2.5rem; display: block; }
.badge-name { color: #ffd700; font-size: 0.75rem; font-weight: 800; margin-top: 0.3rem; }

/* ── Progress Bar override ── */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #e94560, #ffd700) !important;
    border-radius: 10px !important;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #e94560, #6a82fb) !important;
    color: white !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 0.6rem 2rem !important;
    font-family: 'Nunito', sans-serif !important;
    font-weight: 800 !important;
    font-size: 1rem !important;
    transition: all 0.3s !important;
    box-shadow: 0 4px 20px rgba(233,69,96,0.4) !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(233,69,96,0.6) !important;
}

/* ── Confetti Text ── */
.confetti-row {
    text-align: center;
    font-size: 2rem;
    letter-spacing: 0.3rem;
    animation: bounce 2s infinite;
}
@keyframes bounce {
    0%, 100% {transform: translateY(0);}
    50% {transform: translateY(-10px);}
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab"] {
    color: rgba(255,255,255,0.6) !important;
    font-family: 'Nunito', sans-serif !important;
    font-weight: 700 !important;
}
.stTabs [aria-selected="true"] {
    color: #ffd700 !important;
    border-bottom: 3px solid #ffd700 !important;
}
.stTabs [data-baseweb="tab-list"] {
    background: transparent !important;
    border-bottom: 1px solid rgba(255,255,255,0.1) !important;
}

/* ── Expander ── */
.streamlit-expanderHeader {
    background: rgba(255,255,255,0.05) !important;
    border-radius: 12px !important;
    color: #ffd700 !important;
    font-weight: 700 !important;
}

/* ── Checkbox ── */
.stCheckbox label {
    color: rgba(255,255,255,0.9) !important;
    font-family: 'Nunito', sans-serif !important;
    font-weight: 600 !important;
}

/* ── General text ── */
p, li, label { color: rgba(255,255,255,0.85) !important; }
h1, h2, h3, h4 { color: #fff !important; }
.stMarkdown p { color: rgba(255,255,255,0.85) !important; }

/* ── Input ── */
.stTextInput input, .stSelectbox div {
    background: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
    color: #fff !important;
    border-radius: 12px !important;
}

/* ── Metric ── */
[data-testid="stMetricValue"] {
    color: #ffd700 !important;
    font-family: 'Pacifico', cursive !important;
}
[data-testid="stMetricLabel"] { color: rgba(255,255,255,0.7) !important; }
[data-testid="stMetricDelta"] { color: #38ef7d !important; }

</style>
""", unsafe_allow_html=True)

# ─── Session State Init ─────────────────────────────────────────────────────────
if "tracker_data" not in st.session_state:
    today = date.today().isoformat()
    st.session_state.tracker_data = {}
if "clue_index" not in st.session_state:
    st.session_state.clue_index = 0
if "treasure_found" not in st.session_state:
    st.session_state.treasure_found = False
if "clue_answer" not in st.session_state:
    st.session_state.clue_answer = ""
if "gift_opened" not in st.session_state:
    st.session_state.gift_opened = False
if "wish_submitted" not in st.session_state:
    st.session_state.wish_submitted = False
if "stars" not in st.session_state:
    st.session_state.stars = 0


# ─── Helpers ───────────────────────────────────────────────────────────────────
def birthday_countdown():
    birthday = date(2026, 3, 24)
    today = date.today()
    delta = birthday - today
    if delta.days < 0:
        return 0, 0, 0, 0, True
    total_seconds = delta.total_seconds() if hasattr(delta, 'total_seconds') else delta.days * 86400
    now = datetime.now()
    bday_dt = datetime(2026, 3, 24, 0, 0, 0)
    diff = bday_dt - now
    if diff.total_seconds() <= 0:
        return 0, 0, 0, 0, True
    days = diff.days
    hours = diff.seconds // 3600
    minutes = (diff.seconds % 3600) // 60
    seconds = diff.seconds % 60
    return days, hours, minutes, seconds, False


QUOTES = [
    ("The future belongs to those who believe in the beauty of their dreams.", "Eleanor Roosevelt"),
    ("You are braver than you believe, stronger than you seem, and smarter than you think.", "A.A. Milne"),
    ("Don't watch the clock; do what it does. Keep going.", "Sam Levenson"),
    ("Success is not final, failure is not fatal: It is the courage to continue that counts.", "Winston Churchill"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("It always seems impossible until it's done.", "Nelson Mandela"),
    ("The secret of getting ahead is getting started.", "Mark Twain"),
    ("You have within you right now, everything you need to deal with whatever the world can throw at you.", "Brian Tracy"),
    ("Hard work beats talent when talent doesn't work hard.", "Tim Notke"),
    ("Great things never come from comfort zones.", "Anonymous"),
]

TRACKER_ITEMS = [
    {"emoji": "📚", "name": "Morning Study (1 hr)", "key": "morning_study", "points": 20},
    {"emoji": "🏃", "name": "Exercise / Walk (30 min)", "key": "exercise", "points": 15},
    {"emoji": "📖", "name": "Evening Study (1 hr)", "key": "evening_study", "points": 20},
    {"emoji": "🥗", "name": "Healthy Eating", "key": "healthy_eating", "points": 10},
    {"emoji": "🧘", "name": "Meditation / Deep Breathing", "key": "meditation", "points": 10},
    {"emoji": "📔", "name": "Read a Book (20 min)", "key": "reading", "points": 15},
    {"emoji": "🚿", "name": "Morning Routine Done", "key": "morning_routine", "points": 5},
    {"emoji": "📵", "name": "No Screen after 10 PM", "key": "no_screen", "points": 15},
    {"emoji": "😴", "name": "Sleep by 11:00 PM", "key": "sleep_time", "points": 10},
    {"emoji": "🙏", "name": "Help someone today", "key": "helped_someone", "points": 10},
]

CLUES = [
    {
        "clue": "I have keys but no locks, I have space but no room, you can enter but can't go inside. What am I?",
        "hint": "You're using me right now...",
        "answer": "KEYBOARD",
        "next": "Great! Now find your favourite spot in the house — where you love to sit and dream! 🛋️"
    },
    {
        "clue": "I speak without a mouth, hear without ears, have no body, but I come alive with wind. What am I?",
        "hint": "Think of music, of sound...",
        "answer": "ECHO",
        "next": "You got it! The next clue is hidden where your shoes sleep every night! 👟"
    },
    {
        "clue": "The more you take, the more you leave behind. What am I?",
        "hint": "Think of walking...",
        "answer": "FOOTSTEPS",
        "next": "Brilliant!! Check under your study table — something is waiting there! 📚"
    },
    {
        "clue": "I have cities, but no houses live there; mountains, but no trees grow; water, but no fish swim. What am I?",
        "hint": "You might have one in your Geography Book...",
        "answer": "MAP",
        "next": "Almost there, champ! The final treasure is where the family eats together! 🍽️"
    },
    {
        "clue": "I'm not alive, but I can die. I have no lungs, but need air to thrive. What am I?",
        "hint": "Think of flames...",
        "answer": "FIRE",
        "next": "🎉🎊 YOU FOUND IT! Ask Didi for your REAL surprise gift! She's been hiding it! 🎁"
    },
]

BADGES = [
    ("🌟", "Star Learner"),
    ("💪", "Iron Will"),
    ("📚", "Bookworm"),
    ("🏃", "Fit Fighter"),
    ("🧠", "Big Brain"),
    ("🎯", "Goal Getter"),
    ("❤️", "Kind Heart"),
    ("🦁", "Brave Soul"),
    ("🎓", "Future Scholar"),
    ("🚀", "Sky High"),
    ("🏆", "Champion"),
    ("✨", "Shining Star"),
]

# ─── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<div style='text-align:center; padding: 1rem 0;'>", unsafe_allow_html=True)
    st.markdown("<span style='font-size:4rem;'>🎂</span>", unsafe_allow_html=True)
    st.markdown("<p style='font-family:Pacifico,cursive; font-size:1.2rem; color:#ffd700; text-align:center;'>Shlok's Birthday</p>", unsafe_allow_html=True)
    st.markdown("<p style='color:rgba(255,255,255,0.6); font-size:0.85rem; text-align:center;'>Turning 15 on 24 March 2026</p>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("---")
    
    page = st.radio("", [
        "🏠  Home & Countdown",
        "💌  Letters of Love",
        "✅  Daily Tracker",
        "🌟  Motivation Zone",
        "🗺️  Treasure Hunt",
        "🏅  My Achievements",
        "💫  Wish Board",
        "🎁  Gift Reveal",
    ], label_visibility="hidden")
    
    st.markdown("---")
    days, h, m, s, done = birthday_countdown()
    if not done:
        st.markdown(f"<p style='color:#ffd700; font-weight:800; text-align:center; font-size:0.9rem;'>⏳ {days}d {h}h {m}m left!</p>", unsafe_allow_html=True)
    else:
        st.markdown("<p style='color:#38ef7d; font-weight:800; text-align:center;'>🎉 It's your Birthday!</p>", unsafe_allow_html=True)
    
    st.markdown("<p style='color:rgba(255,255,255,0.4); font-size:0.75rem; text-align:center; margin-top:2rem;'>Made with ❤️ by your Didi</p>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 1: HOME & COUNTDOWN
# ═══════════════════════════════════════════════════════════════════════════════
if page == "🏠  Home & Countdown":
    # Hero
    st.markdown("""
    <div class="hero-container">
        <div class="confetti-row">🎉 🎊 🎈 🥳 🎁 🎂 🎈 🎊 🎉</div>
        <h1 class="hero-title">Happy Birthday Shlok! 🎂</h1>
        <p class="hero-subtitle">The boy who makes our family complete 💛</p>
        <div class="stars-rain">⭐ ✨ 🌟 💫 ⭐ ✨ 🌟 💫 ⭐</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Countdown
    days, hours, minutes, seconds, is_birthday = birthday_countdown()
    
    if not is_birthday:
        st.markdown('<p class="section-title">⏳ Countdown to 15 ⏳</p>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="countdown-container">
            <div class="countdown-box">
                <span class="countdown-number">{days:02d}</span>
                <span class="countdown-label">Days</span>
            </div>
            <div class="countdown-box" style="background: linear-gradient(135deg, #6a82fb, #fc5c7d);">
                <span class="countdown-number">{hours:02d}</span>
                <span class="countdown-label">Hours</span>
            </div>
            <div class="countdown-box" style="background: linear-gradient(135deg, #f9d423, #ff4e50);">
                <span class="countdown-number">{minutes:02d}</span>
                <span class="countdown-label">Minutes</span>
            </div>
            <div class="countdown-box" style="background: linear-gradient(135deg, #11998e, #38ef7d);">
                <span class="countdown-number">{seconds:02d}</span>
                <span class="countdown-label">Seconds</span>
            </div>
        </div>
        <p style="text-align:center; color:rgba(255,255,255,0.5); font-size:0.85rem; margin-top:0.5rem;">🔄 Refresh the page to update the countdown!</p>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="card" style="text-align:center; background: linear-gradient(135deg, rgba(249,212,35,0.2), rgba(255,78,80,0.2));">
            <p style="font-size:5rem;">🎂🎉🥳🎊🎁</p>
            <p style="font-family:Pacifico,cursive; font-size:2.5rem; color:#ffd700;">IT'S YOUR BIRTHDAY!!</p>
            <p style="color:rgba(255,255,255,0.9); font-size:1.2rem;">Today is YOUR day, Shlok! 🌟</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Quick Stats
    st.markdown('<p class="section-title">🎯 Your Journey So Far</p>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Years of Joy", "15 🎂", "Growing up!")
    with col2:
        st.metric("Class", "9th Grade 📚", "Almost 10th!")
    with col3:
        birthday_2026 = date(2026, 3, 24)
        days_alive = (birthday_2026 - date(2011, 3, 24)).days
        st.metric("Days Alive", f"{days_alive:,} 🌅", "Every day counts!")
    with col4:
        st.metric("Hearts That Love You", "∞ ❤️", "Uncountable!")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Fun facts
    st.markdown('<p class="section-title">✨ Fun Birthday Facts About You!</p>', unsafe_allow_html=True)
    
    facts = [
        ("🌸", "March Baby!", "March babies are said to be creative, optimistic, and highly imaginative. That's totally you!"),
        ("♈", "Aries Sign", "Aries are natural-born leaders — passionate, confident, and determined. Born between March 21–April 19!"),
        ("🎵", "March 24 Magic", "On March 24, 1874 — Harry Houdini, the greatest magician, was born. Magic runs on your birthday!"),
        ("🌍", "In 2011...", "The year you were born, Facebook hit 600 million users and the world's population crossed 7 billion!"),
    ]
    
    col1, col2 = st.columns(2)
    for i, (emoji, title, text) in enumerate(facts):
        with (col1 if i % 2 == 0 else col2):
            st.markdown(f"""
            <div class="card">
                <p style="font-size:2.5rem; margin:0;">{emoji}</p>
                <p style="font-family:Pacifico,cursive; font-size:1.2rem; color:#ffd700; margin:0.3rem 0;">{title}</p>
                <p style="color:rgba(255,255,255,0.8); font-size:0.95rem; margin:0;">{text}</p>
            </div>
            """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 2: LETTERS OF LOVE
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "💌  Letters of Love":
    st.markdown("""
    <div class="hero-container">
        <p style="font-size:4rem;">💌</p>
        <h1 class="hero-title">Letters of Love</h1>
        <p class="hero-subtitle">Words from the people who love you most 🏡</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Sister's message
    st.markdown("""
    <div class="msg-card msg-sister">
        <div class="msg-author" style="color:#fc5c7d;">💖 From Your Didi </div>
        <div class="msg-text">
            Hey Shlok, my little champ! 🌟<br><br>
            I still remember the day you came into our home — a tiny little bundle of joy who turned everything upside down in the best possible way. You were so small, yet somehow you filled every corner of our house with noise, laughter, and life.<br><br>
            And now here you are — turning 15. FIFTEEN! How did that happen so fast?! 😭<br><br>
            Watching you grow has been the greatest privilege of my life. I've seen you stumble, fall, get back up, and shine brighter every time. You are <strong style="color:#ffd700;">not just my brother — you are my best friend, my partner in crime, my reason to smile</strong> on even the hardest days.<br><br>
            I want you to know: whatever happens in life, your Didi will ALWAYS be in your corner. Always. No matter what. 🤛<br><br>
            On this birthday, I have only one wish — may you dream big, work hard, and never forget how special you truly are. dont just take challenges, do follow it with consistency and motivation. The world doesn't know yet what's coming for it... but I do. 😉<br><br>
            <em style="color:#ffd700;">Happy 15th Birthday, my dearest Shlok. I love you to the moon and beyond the stars. I even want you to choose your friends wisely- you have to make mumma pappa proud. you want to become a great businessman, so start wrking from now. 🌙✨</em><br><br>
            — Your forever Didi 💕
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Mom's message
    st.markdown("""
    <div class="msg-card msg-mom">
        <div class="msg-author" style="color:#ffd93d;">🌺 From Mumma (Mom)</div>
        <div class="msg-text">
            My jaan, my Shlok 💛<br><br>
            15 years ago, when I first held you in my arms, I made you a silent promise — that I would do everything in my power to give you a life full of love, opportunity, and happiness. And every single day since then, you've made that promise the easiest one to keep, because you are <strong style="color:#ffd700;">the most precious gift God ever gave me</strong>.<br><br>
            I see so much potential in you — the way you think, the way you care for others, the kindness in your eyes. You are <strong style="color:#ffd700;">growing into an extraordinary young man</strong>, and every day I am more proud of you than the day before.<br><br>
            At 15, you are standing at the doorstep of life's most exciting adventure. Study hard, yes — but also live fully, laugh loudly, and love genuinely. Remember: marks matter, but your character matters MORE.<br><br>
            <em>I prayed for you before you were born, and I will pray for you every day until my last breath. You are the light of my life, my sunflower in every storm.</em> 🌻<br><br>
            <em style="color:#ffd700;">Happy Birthday, my bachcha. May God always keep you safe, healthy, and smiling. 🙏</em><br><br>
            — Your Mummy, forever and always ❤️
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Dad's message
    st.markdown("""
    <div class="msg-card msg-dad">
        <div class="msg-author" style="color:#4facfe;">🦁 From Papa </div>
        <div class="msg-text">
            Son,<br><br>
            Men of few words sometimes feel the most. Today, on your 15th birthday, I want to break that habit and tell you everything I always feel but rarely say.<br><br>
            <strong style="color:#ffd700;">I am SO proud of you.</strong><br><br>
            Not just for your grades or your achievements — but for who you ARE. For the way you laugh, for the respect you show, for the effort you put in even when it's hard. I see you, son. I see all of it.<br><br>
            At 15, I want you to know: <strong style="color:#ffd700;">you are ready to take on the world.</strong> You have our values in your heart, you have your sister's wisdom to guide you, and you have your mother's love to fuel you. What more does a young man need?<br><br>
            Work hard. Be honest. Be kind. Stand tall even when life tries to bend you. And whenever you doubt yourself — remember you carry the strength of generations behind you.<br><br>
            <em>One day, when you look back at this age, I hope you remember it as the year everything clicked — when the boy started becoming the man.</em><br><br>
            <em style="color:#ffd700;">Happy Birthday, my champion. The best is yet to come. 🏆</em><br><br>
            — Your Papa, your biggest fan 💪
        </div>
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 3: DAILY TRACKER
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "✅  Daily Tracker":
    st.markdown("""
    <div class="hero-container">
        <p style="font-size:3rem;">✅</p>
        <h1 class="hero-title">Daily Routine Tracker</h1>
        <p class="hero-subtitle">Build great habits, one day at a time 💪</p>
    </div>
    """, unsafe_allow_html=True)
    
    today_str = date.today().strftime("%A, %d %B %Y")
    st.markdown(f"<p style='text-align:center; color:#ffd700; font-size:1.1rem; font-weight:700;'>📅 Today: {today_str}</p>", unsafe_allow_html=True)
    
    # Initialize today's data
    today_key = date.today().isoformat()
    if today_key not in st.session_state.tracker_data:
        st.session_state.tracker_data[today_key] = {item["key"]: False for item in TRACKER_ITEMS}
    
    today_data = st.session_state.tracker_data[today_key]
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Tracker items
    st.markdown('<p class="section-title">🎯 Today\'s Checklist</p>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    total_points = 0
    earned_points = 0
    
    for i, item in enumerate(TRACKER_ITEMS):
        total_points += item["points"]
        with (col1 if i < 5 else col2):
            checked = st.checkbox(
                f"{item['emoji']} {item['name']} (+{item['points']} pts)",
                value=today_data.get(item["key"], False),
                key=f"tracker_{item['key']}"
            )
            st.session_state.tracker_data[today_key][item["key"]] = checked
            if checked:
                earned_points += item["points"]
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Score display
    progress = earned_points / total_points
    
    if progress == 1.0:
        level_color = "#ffd700"
        level_text = "🏆 LEGEND! Perfect Day!"
        level_emoji = "🌟🌟🌟🌟🌟"
    elif progress >= 0.8:
        level_color = "#38ef7d"
        level_text = "🚀 Amazing! You're on fire!"
        level_emoji = "⭐⭐⭐⭐✨"
    elif progress >= 0.6:
        level_color = "#4facfe"
        level_text = "💪 Good effort! Keep going!"
        level_emoji = "⭐⭐⭐✨✨"
    elif progress >= 0.4:
        level_color = "#f9d423"
        level_text = "📈 Getting better! Push more!"
        level_emoji = "⭐⭐✨✨✨"
    else:
        level_color = "#fc5c7d"
        level_text = "💡 Let's start strong tomorrow!"
        level_emoji = "⭐✨✨✨✨"
    
    st.markdown(f"""
    <div class="card" style="text-align:center; border: 2px solid {level_color}; background: rgba(255,255,255,0.05);">
        <p style="font-size:2.5rem; margin:0;">{level_emoji}</p>
        <p style="font-family:Pacifico,cursive; font-size:1.8rem; color:{level_color}; margin:0.5rem 0;">{earned_points} / {total_points} Points</p>
        <p style="color:{level_color}; font-weight:800; font-size:1.1rem;">{level_text}</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.progress(progress)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Weekly schedule
    st.markdown('<p class="section-title">📅 Ideal Weekly Schedule</p>', unsafe_allow_html=True)
    
    schedule = {
        "Morning (6–8 AM)": ["Wake up, brush- nkki kr, freshen up 🚿", "Light exercise or walk 🏃", "Healthy breakfast 🥣"],
        "School/Study Time(8:30-2:30)": ["Focus fully in class 📚", "Note-taking & active learning ✏️", "No distractions during study 📵"],
        "Afternoon (2:30–4 PM)": ["Short break + snack 🍎", "Homework & assignments 📝", "Revise today's lessons 🔁"],
        "Evening (4–7 PM)": ["Tution, serious study"],
        "Evening (7–8 PM)": ["Physical activity or sport 🏸", "Read for 20 minutes 📖", "Family time 🏡"],
        "Night (9–10:30 PM)": ["Prep for next day 🎒", "Light reading or journaling 📓", "Sleep by 10:30 PM / max 11😴"],
    }
    
    for time_slot, tasks in schedule.items():
        with st.expander(f"🕐 {time_slot}"):
            for task in tasks:
                st.markdown(f"<p style='color:rgba(255,255,255,0.85); padding:0.2rem 0; font-size:0.95rem;'>→ {task}</p>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 4: MOTIVATION ZONE
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "🌟  Motivation Zone":
    st.markdown("""
    <div class="hero-container">
        <p style="font-size:3rem;">🔥</p>
        <h1 class="hero-title">Motivation Zone</h1>
        <p class="hero-subtitle">You're 15. You're unstoppable. You just need to know it. 🚀</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Daily quote
    st.markdown('<p class="section-title">💬 Today\'s Inspiration</p>', unsafe_allow_html=True)
    
    day_of_year = date.today().timetuple().tm_yday
    quote, author = QUOTES[day_of_year % len(QUOTES)]
    
    st.markdown(f"""
    <div class="quote-card">
        <p style="font-size:2.5rem; margin-bottom:1rem;">💡</p>
        <p class="quote-text">"{quote}"</p>
        <p class="quote-author">— {author}</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("✨ Get Another Quote"):
        idx = random.randint(0, len(QUOTES)-1)
        q, a = QUOTES[idx]
        st.markdown(f"""
        <div class="quote-card" style="border-color: rgba(106,130,251,0.3);">
            <p class="quote-text">"{q}"</p>
            <p class="quote-author">— {a}</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # You're growing up message
    st.markdown('<p class="section-title">🦅 You\'re Becoming a Man, Shlok</p>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="card" style="border: 1px solid rgba(249,212,35,0.3);">
        <p style="color:rgba(255,255,255,0.9); font-size:1.1rem; line-height:1.9;">
            Shlok, turning 15 is not just another birthday. It's a <strong style="color:#ffd700;">turning point</strong>.<br><br>
            
        You are no longer a child who just plays and follows rules. You are becoming someone who can 
           understand the world, make decisions, and be responsible.
            
            This is the age when habits formed will last a lifetime. The discipline you build today 
            — in your studies, your health, your mind — will be the foundation you stand on at 25, 30, and beyond.
            
            Maturity doesn't mean losing your fun — it means knowing when to be serious, when to laugh, 
            and how to treat people with kindness and respect.
            
            The world needs people like you — thoughtful, hardworking, confident and good-hearted.
            Don't waste what you have. You're more capable than you know. 🌟
        
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Life lessons
    st.markdown('<p class="section-title">📜 15 Lessons for Your 15th Year</p>', unsafe_allow_html=True)
    
    lessons = [
        ("📚", "Study smart, not just hard", "Understand concepts, don't just memorise. Ask WHY things work."),
        ("💪", "Your body is your temple", "Exercise daily. Eat well. Sleep enough. A fit body fuels a sharp mind."),
        ("🧠", "Read every single day", "Even 20 minutes of reading will make you smarter than 99% of your peers."),
        ("🤝", "Your character is your resume", "Be honest, kind, and reliable. People remember how you made them feel."),
        ("📵", "Control your phone, don't let it control you", "Social media is designed to steal your time. Don't let it."),
        ("🙏", "Respect your parents and elders", "They've walked the path you're just starting. Their wisdom is gold."),
        ("😤", "Learn to handle failure", "You will fail. That's guaranteed. What matters is that you get back up."),
        ("🎯", "Set goals and write them down", "A dream written down with a date becomes a goal. Goals become results."),
        ("🌱", "Be the kind of friend you want to have", "Choose friends who lift you up, not pull you down."),
        ("💬", "Learn to communicate clearly", "Express yourself — your thoughts, your feelings, your needs. Speak up."),
        ("🏃", "Show up, even when you don't feel like it", "Motivation is unreliable. Discipline is what gets results."),
        ("🌍", "Stay curious about the world", "Ask questions. Explore ideas. Never stop learning, ever."),
        ("❤️", "Tell the people you love that you love them", "Life is short. Say it out loud."),
        ("💰", "Start understanding money now", "Spend less than you earn. Save. Be grateful for what you have."),
        ("✨", "Believe in yourself — even when no one else does", "You are enough. You always were. Now go prove it. 🚀"),
    ]
    
    for i, (emoji, title, text) in enumerate(lessons):
        st.markdown(f"""
        <div class="milestone-item">
            <span class="milestone-emoji">{emoji}</span>
            <div>
                <p class="milestone-title">#{i+1} — {title}</p>
                <p class="milestone-text">{text}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 5: TREASURE HUNT
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "🗺️  Treasure Hunt":
    st.markdown("""
    <div class="hero-container">
        <p style="font-size:3.5rem;">🗺️</p>
        <h1 class="hero-title">Birthday Treasure Hunt!</h1>
        <p class="hero-subtitle">5 riddles. 5 clues. One BIG surprise at the end! 🎁</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="card" style="text-align:center;">
        <p style="color:rgba(255,255,255,0.7);">Progress: Clue {min(st.session_state.clue_index + 1, 5)} of 5</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.progress((st.session_state.clue_index) / 5)
    
    if not st.session_state.treasure_found:
        current_clue = CLUES[st.session_state.clue_index]
        
        st.markdown(f"""
        <div class="clue-box">
            <span class="clue-number">🔍 Riddle #{st.session_state.clue_index + 1}</span>
            <p class="clue-text">"{current_clue['clue']}"</p>
            <p style="color:rgba(255,255,255,0.5); font-size:0.9rem; margin-top:1rem;">
                💡 Hint: {current_clue['hint']}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        user_answer = st.text_input("🖊️ Type your answer here:", key=f"clue_answer_{st.session_state.clue_index}", placeholder="What's your answer?")
        
        col1, col2 = st.columns([1, 3])
        with col1:
            if st.button("✅ Submit Answer"):
                if user_answer.strip().upper() == current_clue["answer"].upper():
                    st.balloons()
                    st.success(f"🎉 CORRECT! Amazing, Shlok!")
                    st.markdown(f"""
                    <div class="answer-reveal">
                        ✅ Answer: {current_clue['answer']}<br>
                        <br>📍 {current_clue['next']}
                    </div>
                    """, unsafe_allow_html=True)
                    
                    if st.session_state.clue_index < 4:
                        if st.button("➡️ Next Clue!"):
                            st.session_state.clue_index += 1
                            st.rerun()
                    else:
                        st.session_state.treasure_found = True
                        st.rerun()
                else:
                    st.error("❌ Not quite! Think harder, champ! You can do it! 💪")
        
        with col2:
            if st.button("🔄 Reset Hunt (Start Over)"):
                st.session_state.clue_index = 0
                st.session_state.treasure_found = False
                st.rerun()
        
        # If correct answer was found, show next clue button outside the if
        if user_answer.strip().upper() == current_clue["answer"].upper() and st.session_state.clue_index < 4:
            if st.button("🚀 Move to Next Clue!", key="next_clue_btn"):
                st.session_state.clue_index += 1
                st.rerun()
        elif user_answer.strip().upper() == current_clue["answer"].upper() and st.session_state.clue_index == 4:
            st.session_state.treasure_found = True
            st.rerun()
    
    else:
        st.balloons()
        st.markdown("""
        <div class="card" style="text-align:center; background: linear-gradient(135deg, rgba(249,212,35,0.3), rgba(255,78,80,0.2)); border: 2px solid #ffd700;">
            <p style="font-size:4rem;">🏆🎁🎉🌟🥳</p>
            <p style="font-family:Pacifico,cursive; font-size:2.5rem; color:#ffd700;">YOU FOUND IT!</p>
            <p style="color:rgba(255,255,255,0.9); font-size:1.2rem; line-height:1.8;">
                Congratulations, Shlok! 🎊<br>
                You solved all 5 riddles! You're a genius!<br><br>
                <strong style="color:#ffd700;">Now go find Didi — she has your REAL birthday surprise waiting for you!</strong><br>
                <em>(Hint: Check where she sits most of the time 😜)</em>
            </p>
            <p style="font-size:3rem; margin-top:1rem;">🎁 ❤️ 🎁</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔄 Play Again"):
            st.session_state.clue_index = 0
            st.session_state.treasure_found = False
            st.rerun()

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 6: MY ACHIEVEMENTS
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "🏅  My Achievements":
    st.markdown("""
    <div class="hero-container">
        <p style="font-size:3rem;">🏅</p>
        <h1 class="hero-title">Shlok's Hall of Fame</h1>
        <p class="hero-subtitle">Every badge tells a story of who you are 🌟</p>
    </div>
    """, unsafe_allow_html=True)
    
   
    # Badges
   
    st.markdown('<p class="section-title">🎖️ Your Badges</p>', unsafe_allow_html=True)

    badge_html = """
    <div class="badge-grid">
    """

    for emoji, name in BADGES:
      badge_html += f"""
        <div class="badge">
            <span class="badge-emoji">{emoji}</span>
            <span class="badge-name">{name}</span>
        </div>
        """

    badge_html += "</div>"

    st.html(badge_html)

   
    
    # Timeline milestones
    st.markdown('<p class="section-title">📅 Your Life Milestones</p>', unsafe_allow_html=True)
    
    milestones = [
        ("2011", "🍼", "Born into Love", "On 24th March 2011, you arrived and made our family COMPLETE. The most beautiful day! 💛"),
        ("2013", "👶", "First Words & First Steps", "You started walking and talking — and honestly, haven't stopped since! (Adhi tr bolat navtha, but jasa bolayla lagla ki saglyanna shanta karavla, Specialy mala) 😂"),
        ("2016", "🏫", "School Begins", "The day you first wore your school uniform was one of the proudest moments for all of us."),
        ("2019", "📚", "Discovering Your Love for Learning", "You showed us you could work hard when something truly interests you."),
        ("2022", "🏆", "Growing Responsibilities", "You started taking care of things on your own — proof you're maturing beautifully."),
        ("2024", "📱", "High School Begins", "Class 9! The beginning of the most important phase of your academic journey."),
        ("2026", "🎂", "Turning 15!", "Today you turn 15 — and the world better watch out. You're just getting started! 🚀"),
        ("Future", "⭐", "Your Best Chapters Are Ahead", "10th boards, college, career, dreams... All of it is waiting for you. We can't wait! ✨"),
    ]
    
    for year, emoji, title, text in milestones:
        st.markdown(f"""
        <div class="milestone-item">
            <div style="min-width:55px; text-align:center;">
                <p style="font-family:Pacifico,cursive; font-size:1rem; color:#e94560; margin:0;">{year}</p>
                <p style="font-size:1.8rem; margin:0;">{emoji}</p>
            </div>
            <div>
                <p class="milestone-title">{title}</p>
                <p class="milestone-text">{text}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Personality traits
    st.markdown('<p class="section-title">💎 What Makes You, YOU</p>', unsafe_allow_html=True)
    
    traits = [
        ("Curiosity", 92, "#ffd700"),
        ("Kindness", 95, "#fc5c7d"),
        ("Determination", 85, "#4facfe"),
        ("Creativity", 88, "#38ef7d"),
        ("Loyalty", 97, "#e94560"),
        ("Humor", 90, "#f9d423"),
    ]
    
    for trait, value, color in traits:
        st.markdown(f"<p style='color:{color}; font-weight:700; margin-bottom:0.2rem;'>{trait}: {value}%</p>", unsafe_allow_html=True)
        st.progress(value / 100)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 7: WISH BOARD
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "💫  Wish Board":
    st.markdown("""
    <div class="hero-container">
        <p style="font-size:3rem;">💫</p>
        <h1 class="hero-title">Shlok's Wish Board</h1>
        <p class="hero-subtitle">Dream it. Write it. Make it real. ✨</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Birthday Wish
    st.markdown('<p class="section-title">🕯️ Make a Birthday Wish</p>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="quote-card">
        <p style="font-size:3rem; margin:0;">🕯️</p>
        <p style="color:rgba(255,255,255,0.8); font-size:1.1rem; margin-top:1rem;">
            Close your eyes. Breathe deeply. Think of your biggest dream.<br>
            Now write it below. Wishes shared with the universe have a way of coming true. ✨
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    wish = st.text_area("🌟 My Birthday Wish:", placeholder="I wish for...", height=100)
    
    if st.button("🕯️ Blow the Candles & Make My Wish!"):
        if wish:
            st.balloons()
            st.markdown(f"""
            <div class="card" style="text-align:center; background: linear-gradient(135deg, rgba(249,212,35,0.2), rgba(252,92,125,0.15));">
                <p style="font-size:3rem;">✨🌟💫</p>
                <p style="font-family:Pacifico,cursive; font-size:1.5rem; color:#ffd700;">Your wish has been sent to the universe!</p>
                <p style="color:rgba(255,255,255,0.85); font-size:1.05rem; font-style:italic;">"{wish}"</p>
                <p style="color:rgba(255,255,255,0.6); margin-top:1rem;">Keep working towards it, Shlok. Dreams come true for those who dare to chase them! 🚀</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.warning("Write your wish first! 😊")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Goals for 15th year
    st.markdown('<p class="section-title">🎯 Goals for My 15th Year</p>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="card">
        <p style="color:#ffd700; font-weight:700; font-size:1.05rem;">Set 3 goals you want to achieve before turning 16:</p>
    </div>
    """, unsafe_allow_html=True)
    
    goal1 = st.text_input("🎯 Goal 1 (Academic):", placeholder="e.g., Score 85%+ in 9th grade exams")
    goal2 = st.text_input("💪 Goal 2 (Health/Fitness):", placeholder="e.g., Run 3km without stopping")
    goal3 = st.text_input("🌱 Goal 3 (Personal Growth):", placeholder="e.g., Read 10 books this year")
    goal4 = st.text_input("🌱 Goal 4 (Behaviour):", placeholder="e.g., Behave and talk respectfully")
    
    if st.button("📌 Save My Goals for This Year"):
        if goal1 or goal2 or goal3:
            st.success("🎉 Goals saved! Read them every morning when you wake up. Repeat. Believe. Achieve!")
            st.markdown(f"""
            <div class="card">
                <p style="font-family:Pacifico,cursive; color:#ffd700; font-size:1.2rem; margin-bottom:1rem;">📋 My Goals for Year 15</p>
                {"<p style='color:rgba(255,255,255,0.9);'>🎯 " + goal1 + "</p>" if goal1 else ""}
                {"<p style='color:rgba(255,255,255,0.9);'>💪 " + goal2 + "</p>" if goal2 else ""}
                {"<p style='color:rgba(255,255,255,0.9);'>🌱 " + goal3 + "</p>" if goal3 else ""}
                <p style="color:rgba(255,255,255,0.5); font-size:0.85rem; margin-top:1rem;">Set on {date.today().strftime('%d %B %Y')} 🗓️</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Letter to future self
    st.markdown('<p class="section-title">📮 Letter to Future Shlok  (Age 20)</p>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="quote-card">
        <p style="color:rgba(255,255,255,0.8);">Write a letter to yourself at age 20. What do you hope for? What do you want to remember?<br>
        <em style="color:rgba(255,255,255,0.5);">(Screenshot this and keep it somewhere safe!)</em></p>
    </div>
    """, unsafe_allow_html=True)
    
    letter = st.text_area("✉️ Dear 20-year-old Shlok...", height=200, placeholder="Hey future me! Right now I am 15 and...")
    
    if st.button("📮 Seal the Letter"):
        if letter:
            st.success("💌 Letter sealed! Come back to this when you turn 20. Promise yourself to read it!")
            st.markdown(f"""
            <div class="msg-card msg-sister">
                <p style="font-family:Caveat,cursive; font-size:1.3rem; color:#ffd700;">📮 Sealed on {date.today().strftime('%d %B %Y')}</p>
                <p style="color:rgba(255,255,255,0.85); white-space:pre-wrap; font-size:1rem;">{letter}</p>
                <p style="color:rgba(255,255,255,0.5); font-size:0.85rem; margin-top:1rem;">— Shlok, age 15 🌟</p>
            </div>
            """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 8: GIFT REVEAL
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "🎁  Gift Reveal":
    st.markdown("""
    <div class="hero-container">
        <p style="font-size:3.5rem;">🎁</p>
        <h1 class="hero-title">Your Special Gifts!</h1>
        <p class="hero-subtitle">Open each gift with love 💛</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Gift boxes
    gifts = [
        {
            "icon": "💌",
            "wrap_text": "Gift #1 — From Didi",
            "wrap_color": "linear-gradient(135deg, #fc5c7d, #6a82fb)",
            "content_icon": "💌",
            "title": "This Website — Forever Yours",
            "message": "Shlok, this entire website — every word, every clue, every design — was made by your Didi just for you. Because you deserve something that is entirely, uniquely YOURS. Save it, revisit it, read the letters whenever you need to feel loved. I put my whole heart into this for you. Happy Birthday! 🎂"
        },
        {
            "icon": "📚",
            "wrap_text": "Gift #2 — From Maa",
            "wrap_color": "linear-gradient(135deg, #ff6b6b, #ffd93d)",
            "content_icon": "📚",
            "title": "A Promise of Support",
            "message": "Your Maa's gift to you is her unconditional support in everything you pursue — your education, your dreams, your passions. Whenever you feel lost, come to her. She will always be your anchor and your greatest cheerleader. 🌺"
        },
        {
            "icon": "🦁",
            "wrap_text": "Gift #3 — From Papa",
            "wrap_color": "linear-gradient(135deg, #4facfe, #00f2fe)",
            "content_icon": "🦁",
            "title": "Wisdom & Strength",
            "message": "Papa's gift to you is his time, his guidance, and his stories. Ask him anything — about life, career, decisions. He has walked the path you're stepping onto. His door is always open, and his shoulders are always strong enough to carry your worries. 💪"
        },
        {
            "icon": "🌟",
            "wrap_text": "🎁 Bonus — Secret Gift",
            "wrap_color": "linear-gradient(135deg, #f9d423, #ff4e50)",
            "content_icon": "🎊",
            "title": "The Best Gift of All",
            "message": "The best gift you already have — a family who loves you endlessly, a sister who would move mountains for you, parents who sacrifice daily for your future, and 15 years of the most wonderful memories. You are RICH in love, Shlok. Never forget that. ❤️🏡"
        },
    ]
    
    for i, gift in enumerate(gifts):
        col1, col2 = st.columns([2, 3])
        with col1:
            st.markdown(f"""
            <div class="gift-wrap" style="background: {gift['wrap_color']};">
                <p style="font-size:3rem; margin:0;">{gift['icon']}</p>
                <p style="font-family:Pacifico,cursive; color:#fff; font-size:1.1rem; margin:0.5rem 0;">{gift['wrap_text']}</p>
                <p style="color:rgba(255,255,255,0.8); font-size:0.85rem;">Click to Open 👆</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            with st.expander(f"🎁 Open {gift['wrap_text']}"):
                st.markdown(f"""
                <div style="padding:0.5rem;">
                    <p style="font-size:2.5rem; text-align:center;">{gift['content_icon']}</p>
                    <p style="font-family:Pacifico,cursive; font-size:1.3rem; color:#ffd700; text-align:center;">{gift['title']}</p>
                    <p style="color:rgba(255,255,255,0.9); line-height:1.8; font-size:0.95rem;">{gift['message']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
    
    # Final message
    st.markdown("""
    <div class="card" style="text-align:center; background: linear-gradient(135deg, rgba(249,212,35,0.15), rgba(252,92,125,0.15)); border: 2px solid rgba(255,215,0,0.4);">
        <p style="font-size:3rem; margin:0;">🎂🎉🥳🎊🎁✨🌟💛❤️🚀</p>
        <p style="font-family:Pacifico,cursive; font-size:2rem; color:#ffd700; margin:0.5rem 0;">Happy 15th Birthday, Shlok!</p>
        <p style="color:rgba(255,255,255,0.85); font-size:1.1rem; line-height:1.8;">
            May this year bring you joy, clarity, growth, and a thousand reasons to smile.<br>
            You are deeply loved. You are incredibly capable. And the world is lucky to have you. 🌍<br><br>
            <em style="color:#ffd700;">— With all our love, always. Your family. ❤️</em>
        </p>
    </div>
    """, unsafe_allow_html=True)