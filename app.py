"""
╔══════════════════════════════════════════════════════════════════╗
║          TACTICAL OS — PYTHON COMMAND CENTER                    ║
║          Neural Sound-Architect Edition v1.0                    ║
║          Deploy: streamlit run app.py                           ║
╚══════════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import time
import random
from datetime import datetime

# ── PAGE CONFIG (Must be first Streamlit call) ─────────────────────
st.set_page_config(
    page_title="TACTICAL OS — Python Command Center",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ══════════════════════════════════════════════════════════════════
#  GLOBAL CSS — THE ENTIRE VISUAL SKIN OF THE TACTICAL OS
# ══════════════════════════════════════════════════════════════════
def inject_global_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Share+Tech+Mono&family=Rajdhani:wght@300;400;600;700&display=swap');

    /* ── ROOT VARIABLES ── */
    :root {
        --neon-cyan:    #00ffff;
        --neon-green:   #00ff88;
        --neon-red:     #ff003c;
        --neon-amber:   #ffaa00;
        --neon-purple:  #bf00ff;
        --bg-void:      #020408;
        --bg-panel:     #070d14;
        --bg-card:      #0a1525;
        --border-glow:  rgba(0, 255, 255, 0.3);
        --text-dim:     #4a6a8a;
        --text-body:    #8ab4cc;
    }

    /* ── GLOBAL RESET ── */
    .stApp {
        background: var(--bg-void) !important;
        background-image:
            radial-gradient(ellipse at 20% 0%, rgba(0,255,255,0.04) 0%, transparent 60%),
            radial-gradient(ellipse at 80% 100%, rgba(191,0,255,0.04) 0%, transparent 60%),
            linear-gradient(180deg, #020408 0%, #030810 50%, #020408 100%) !important;
        font-family: 'Rajdhani', sans-serif !important;
    }

    /* Scrollbar */
    ::-webkit-scrollbar { width: 4px; }
    ::-webkit-scrollbar-track { background: #020408; }
    ::-webkit-scrollbar-thumb { background: var(--neon-cyan); border-radius: 2px; }

    /* ── SIDEBAR — THE TACTICAL BACKPACK ── */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #040c18 0%, #020810 100%) !important;
        border-right: 1px solid rgba(0,255,255,0.15) !important;
        box-shadow: 4px 0 30px rgba(0,255,255,0.05) !important;
    }
    section[data-testid="stSidebar"] * {
        color: var(--text-body) !important;
        font-family: 'Share Tech Mono', monospace !important;
    }

    /* ── HIDE DEFAULT STREAMLIT CHROME ── */
    #MainMenu, footer, header { visibility: hidden; }
    .block-container {
        padding: 1rem 2rem 2rem 2rem !important;
        max-width: 100% !important;
    }

    /* ── METRIC CARDS ── */
    [data-testid="stMetric"] {
        background: var(--bg-card) !important;
        border: 1px solid rgba(0,255,255,0.15) !important;
        border-radius: 8px !important;
        padding: 1rem 1.2rem !important;
        position: relative !important;
        overflow: hidden !important;
        transition: all 0.3s ease !important;
    }
    [data-testid="stMetric"]:hover {
        border-color: rgba(0,255,255,0.5) !important;
        box-shadow: 0 0 20px rgba(0,255,255,0.1) !important;
        transform: translateY(-2px) !important;
    }
    [data-testid="stMetric"]::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 1px;
        background: linear-gradient(90deg, transparent, var(--neon-cyan), transparent);
    }
    [data-testid="stMetricLabel"] p {
        color: var(--text-dim) !important;
        font-family: 'Share Tech Mono', monospace !important;
        font-size: 0.7rem !important;
        letter-spacing: 2px !important;
        text-transform: uppercase !important;
    }
    [data-testid="stMetricValue"] {
        color: var(--neon-cyan) !important;
        font-family: 'Orbitron', monospace !important;
        font-size: 1.6rem !important;
        font-weight: 700 !important;
    }
    [data-testid="stMetricDelta"] {
        color: var(--neon-green) !important;
        font-family: 'Share Tech Mono', monospace !important;
    }

    /* ── BUTTONS ── */
    .stButton > button {
        background: transparent !important;
        border: 1px solid var(--neon-cyan) !important;
        color: var(--neon-cyan) !important;
        font-family: 'Share Tech Mono', monospace !important;
        font-size: 0.85rem !important;
        letter-spacing: 2px !important;
        text-transform: uppercase !important;
        border-radius: 4px !important;
        padding: 0.6rem 1.5rem !important;
        transition: all 0.2s ease !important;
        position: relative !important;
        overflow: hidden !important;
    }
    .stButton > button:hover {
        background: rgba(0,255,255,0.08) !important;
        box-shadow: 0 0 20px rgba(0,255,255,0.3), inset 0 0 20px rgba(0,255,255,0.05) !important;
        transform: translateY(-1px) !important;
    }
    .stButton > button:active {
        transform: translateY(0) !important;
        box-shadow: 0 0 8px rgba(0,255,255,0.5) !important;
    }

    /* ── CODE BLOCKS ── */
    .stCodeBlock, pre, code {
        background: #050e1a !important;
        border: 1px solid rgba(0,255,255,0.2) !important;
        border-radius: 6px !important;
        font-family: 'Share Tech Mono', monospace !important;
        font-size: 0.82rem !important;
    }

    /* ── EXPANDER ── */
    .streamlit-expanderHeader {
        background: var(--bg-card) !important;
        border: 1px solid rgba(0,255,255,0.2) !important;
        border-radius: 6px !important;
        color: var(--neon-cyan) !important;
        font-family: 'Share Tech Mono', monospace !important;
    }
    .streamlit-expanderContent {
        background: var(--bg-panel) !important;
        border: 1px solid rgba(0,255,255,0.1) !important;
        border-top: none !important;
    }

    /* ── SELECTBOX / INPUT ── */
    .stSelectbox > div > div,
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: var(--bg-card) !important;
        border: 1px solid rgba(0,255,255,0.25) !important;
        border-radius: 4px !important;
        color: var(--neon-cyan) !important;
        font-family: 'Share Tech Mono', monospace !important;
    }

    /* ── PROGRESS BAR ── */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, var(--neon-cyan), var(--neon-purple)) !important;
    }

    /* ── DIVIDER ── */
    hr {
        border-color: rgba(0,255,255,0.1) !important;
        margin: 1.5rem 0 !important;
    }

    /* ── RADIO BUTTONS ── */
    .stRadio > div { flex-direction: row !important; gap: 1rem !important; }
    .stRadio label {
        background: var(--bg-card) !important;
        border: 1px solid rgba(0,255,255,0.2) !important;
        border-radius: 4px !important;
        padding: 0.4rem 1rem !important;
        color: var(--text-body) !important;
        font-family: 'Share Tech Mono', monospace !important;
        cursor: pointer !important;
        transition: all 0.2s !important;
    }
    .stRadio label:hover {
        border-color: var(--neon-cyan) !important;
        color: var(--neon-cyan) !important;
    }

    /* ── CUSTOM COMPONENT CLASSES ── */
    .tac-title {
        font-family: 'Orbitron', monospace;
        font-size: 2.8rem;
        font-weight: 900;
        color: var(--neon-cyan);
        text-shadow: 0 0 30px rgba(0,255,255,0.5), 0 0 60px rgba(0,255,255,0.2);
        letter-spacing: 4px;
        line-height: 1.1;
        margin: 0;
    }
    .tac-subtitle {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.85rem;
        color: var(--text-dim);
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-top: 0.3rem;
    }
    .tac-section-header {
        font-family: 'Orbitron', monospace;
        font-size: 1rem;
        color: var(--neon-cyan);
        letter-spacing: 4px;
        text-transform: uppercase;
        border-left: 3px solid var(--neon-cyan);
        padding-left: 0.8rem;
        margin: 1.5rem 0 1rem 0;
    }
    .panel-card {
        background: var(--bg-card);
        border: 1px solid rgba(0,255,255,0.12);
        border-radius: 8px;
        padding: 1.2rem 1.5rem;
        margin: 0.5rem 0;
        position: relative;
        overflow: hidden;
    }
    .panel-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(0,255,255,0.5), transparent);
    }
    .concept-badge {
        display: inline-block;
        background: rgba(0,255,255,0.08);
        border: 1px solid rgba(0,255,255,0.3);
        border-radius: 3px;
        padding: 0.15rem 0.6rem;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.72rem;
        color: var(--neon-cyan);
        letter-spacing: 1px;
        text-transform: uppercase;
        margin: 0.15rem;
    }
    .badge-green {
        background: rgba(0,255,136,0.08);
        border-color: rgba(0,255,136,0.3);
        color: var(--neon-green);
    }
    .badge-amber {
        background: rgba(255,170,0,0.08);
        border-color: rgba(255,170,0,0.3);
        color: var(--neon-amber);
    }
    .badge-red {
        background: rgba(255,0,60,0.08);
        border-color: rgba(255,0,60,0.3);
        color: var(--neon-red);
    }
    .badge-purple {
        background: rgba(191,0,255,0.08);
        border-color: rgba(191,0,255,0.3);
        color: var(--neon-purple);
    }
    .xp-bar-container {
        background: rgba(0,255,255,0.05);
        border: 1px solid rgba(0,255,255,0.15);
        border-radius: 3px;
        height: 8px;
        overflow: hidden;
        margin: 0.3rem 0;
    }
    .xp-bar-fill {
        height: 100%;
        background: linear-gradient(90deg, #00ffff, #bf00ff);
        border-radius: 3px;
        transition: width 0.8s ease;
        box-shadow: 0 0 10px rgba(0,255,255,0.5);
    }
    .sfx-box {
        background: rgba(255,170,0,0.04);
        border: 1px solid rgba(255,170,0,0.2);
        border-left: 3px solid var(--neon-amber);
        border-radius: 4px;
        padding: 0.8rem 1rem;
        margin: 0.8rem 0;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.78rem;
        color: var(--neon-amber);
        letter-spacing: 0.5px;
    }
    .visual-box {
        background: rgba(191,0,255,0.04);
        border: 1px solid rgba(191,0,255,0.2);
        border-left: 3px solid var(--neon-purple);
        border-radius: 4px;
        padding: 0.8rem 1rem;
        margin: 0.8rem 0;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.78rem;
        color: #bf00ff;
        letter-spacing: 0.5px;
    }
    .intel-box {
        background: rgba(0,255,136,0.04);
        border: 1px solid rgba(0,255,136,0.2);
        border-left: 3px solid var(--neon-green);
        border-radius: 4px;
        padding: 0.8rem 1rem;
        margin: 0.8rem 0;
        font-family: 'Rajdhani', sans-serif;
        font-size: 0.9rem;
        color: var(--neon-green);
    }
    .alert-box {
        background: rgba(255,0,60,0.05);
        border: 1px solid rgba(255,0,60,0.3);
        border-left: 3px solid var(--neon-red);
        border-radius: 4px;
        padding: 0.8rem 1rem;
        margin: 0.8rem 0;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.82rem;
        color: var(--neon-red);
        letter-spacing: 0.5px;
    }
    .quiz-option {
        background: var(--bg-card);
        border: 1px solid rgba(0,255,255,0.15);
        border-radius: 6px;
        padding: 0.8rem 1.2rem;
        margin: 0.4rem 0;
        cursor: pointer;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.85rem;
        color: var(--text-body);
        transition: all 0.2s;
    }
    .level-badge {
        background: linear-gradient(135deg, rgba(0,255,255,0.1), rgba(191,0,255,0.1));
        border: 1px solid rgba(0,255,255,0.4);
        border-radius: 6px;
        padding: 0.5rem 1rem;
        font-family: 'Orbitron', monospace;
        font-size: 0.75rem;
        color: var(--neon-cyan);
        letter-spacing: 2px;
        text-align: center;
    }
    .scan-line {
        position: fixed;
        top: 0; left: 0; right: 0; bottom: 0;
        background: repeating-linear-gradient(
            0deg,
            transparent,
            transparent 2px,
            rgba(0,255,255,0.01) 2px,
            rgba(0,255,255,0.01) 4px
        );
        pointer-events: none;
        z-index: 9999;
    }
    .boot-text {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.82rem;
        color: var(--neon-green);
        line-height: 1.8;
    }
    .glitch-text {
        font-family: 'Orbitron', monospace;
        font-size: 1.1rem;
        color: var(--neon-cyan);
        text-shadow: 0 0 10px var(--neon-cyan);
        letter-spacing: 3px;
    }
    .weapon-stat-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0.4rem 0;
        border-bottom: 1px solid rgba(0,255,255,0.06);
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.8rem;
    }
    .weapon-stat-label { color: var(--text-dim); }
    .weapon-stat-value { color: var(--neon-cyan); }
    </style>
    <div class="scan-line"></div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
#  SESSION STATE — THE GAME'S PERSISTENT MEMORY
# ══════════════════════════════════════════════════════════════════
def init_session_state():
    defaults = {
        "xp":               0,
        "level":            1,
        "completed_quests": [],
        "quiz_scores":      {},
        "player_name":      "OPERATIVE",
        "health":           100,
        "ammo":             47,
        "armor_level":      1,
        "is_alive":         True,
        "current_page":     "🏠 Command Center",
        "theme":            "NEO-TOKYO",
        "boot_complete":    False,
        "drills_done":      set(),
        "streak":           0,
        "last_active":      str(datetime.now().date()),
        "total_code_runs":  0,
        "concepts_learned": [],
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

def add_xp(amount: int, reason: str = ""):
    st.session_state.xp += amount
    st.session_state.total_code_runs += 1
    # Level thresholds
    thresholds = [0,100,250,500,900,1400,2000,2700,3500,4500,6000]
    for i, t in enumerate(thresholds):
        if st.session_state.xp >= t:
            st.session_state.level = i + 1
    st.session_state.armor_level = min(10, st.session_state.level // 2 + 1)

def get_level_name(lvl: int) -> str:
    names = {
        1:"Civilian",2:"Recruit",3:"Field Recruit",4:"Operative",
        5:"Ghost",6:"Specialist",7:"Veteran",8:"Elite",
        9:"Commander",10:"Grandmaster",11:"AI God"
    }
    return names.get(min(lvl, 11), "Grandmaster")

def get_armor_name(lvl: int) -> str:
    armors = {
        1:"Bare Skin",2:"Cloth Vest",3:"Level 1 Kevlar",
        4:"Level 2 Kevlar",5:"Reinforced Plate",6:"Tactical Exo",
        7:"Nano-Weave Suit",8:"Carbon Composite",9:"Plasma Shield",
        10:"Quantum Armor"
    }
    return armors.get(min(lvl, 10), "Quantum Armor")


# ══════════════════════════════════════════════════════════════════
#  SIDEBAR — THE TACTICAL BACKPACK
# ══════════════════════════════════════════════════════════════════
def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style='text-align:center; padding: 0.5rem 0 1rem 0;'>
            <div style='font-family:Orbitron,monospace; font-size:1.1rem; color:#00ffff;
                        letter-spacing:3px; text-shadow: 0 0 15px rgba(0,255,255,0.5);'>
                ⚡ TACTICAL OS
            </div>
            <div style='font-family:"Share Tech Mono",monospace; font-size:0.65rem;
                        color:#4a6a8a; letter-spacing:2px; margin-top:0.2rem;'>
                PYTHON COMMAND CENTER v1.0
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Player card
        xp    = st.session_state.xp
        level = st.session_state.level
        lvl_name = get_level_name(level)
        armor    = get_armor_name(st.session_state.armor_level)
        next_xp  = [100,250,500,900,1400,2000,2700,3500,4500,6000,9999][min(level-1,10)]
        pct      = min(100, int((xp / next_xp) * 100))

        st.markdown(f"""
        <div style='background:#070d14; border:1px solid rgba(0,255,255,0.15);
                    border-radius:8px; padding:1rem; margin-bottom:1rem;'>
            <div style='font-family:"Share Tech Mono",monospace; font-size:0.65rem;
                        color:#4a6a8a; letter-spacing:2px;'>OPERATIVE</div>
            <div style='font-family:Orbitron,monospace; font-size:1rem; color:#00ffff;
                        font-weight:700; margin:0.2rem 0;'>{st.session_state.player_name}</div>
            <div style='font-family:"Share Tech Mono",monospace; font-size:0.7rem;
                        color:#00ff88; margin:0.3rem 0;'>⚔️ {lvl_name} · LVL {level}</div>
            <div style='font-family:"Share Tech Mono",monospace; font-size:0.65rem;
                        color:#4a6a8a; margin-top:0.5rem;'>XP: {xp} / {next_xp}</div>
            <div style='background:rgba(0,255,255,0.05); border:1px solid rgba(0,255,255,0.1);
                        border-radius:2px; height:6px; margin:0.3rem 0; overflow:hidden;'>
                <div style='width:{pct}%; height:100%;
                            background:linear-gradient(90deg,#00ffff,#bf00ff);
                            box-shadow:0 0 8px rgba(0,255,255,0.5);'></div>
            </div>
            <div style='font-family:"Share Tech Mono",monospace; font-size:0.65rem;
                        color:#4a6a8a;'>🛡️ {armor}</div>
        </div>
        """, unsafe_allow_html=True)

        # Combat stats
        st.markdown("""
        <div style='font-family:"Share Tech Mono",monospace; font-size:0.65rem;
                    color:#4a6a8a; letter-spacing:2px; margin-bottom:0.5rem;'>
            ── COMBAT STATS ──
        </div>
        """, unsafe_allow_html=True)

        h = st.session_state.health
        h_color = "#00ff88" if h > 60 else "#ffaa00" if h > 30 else "#ff003c"
        st.markdown(f"""
        <div style='background:#070d14; border:1px solid rgba(0,255,255,0.1);
                    border-radius:6px; padding:0.7rem; margin-bottom:0.5rem;'>
            <div class='weapon-stat-row'>
                <span style='color:#4a6a8a; font-family:"Share Tech Mono",monospace; font-size:0.72rem;'>🩸 HEALTH</span>
                <span style='color:{h_color}; font-family:"Share Tech Mono",monospace; font-size:0.72rem;'>{h} HP</span>
            </div>
            <div style='background:rgba(0,255,255,0.05); border-radius:2px; height:4px; margin:0.2rem 0; overflow:hidden;'>
                <div style='width:{h}%; height:100%; background:{h_color};'></div>
            </div>
            <div class='weapon-stat-row' style='margin-top:0.5rem;'>
                <span style='color:#4a6a8a; font-family:"Share Tech Mono",monospace; font-size:0.72rem;'>🔫 AMMO</span>
                <span style='color:#ffaa00; font-family:"Share Tech Mono",monospace; font-size:0.72rem;'>{st.session_state.ammo} RDS</span>
            </div>
            <div style='background:rgba(255,170,0,0.05); border-radius:2px; height:4px; margin:0.2rem 0; overflow:hidden;'>
                <div style='width:{min(100, st.session_state.ammo*2)}%; height:100%; background:#ffaa00;'></div>
            </div>
            <div class='weapon-stat-row' style='margin-top:0.5rem;'>
                <span style='color:#4a6a8a; font-family:"Share Tech Mono",monospace; font-size:0.72rem;'>💓 STATUS</span>
                <span style='color:#00ff88; font-family:"Share Tech Mono",monospace; font-size:0.72rem;'>{'🟢 ONLINE' if st.session_state.is_alive else '🔴 KIA'}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style='font-family:"Share Tech Mono",monospace; font-size:0.65rem;
                    color:#4a6a8a; letter-spacing:2px; margin:0.8rem 0 0.5rem 0;'>
            ── NAVIGATION ──
        </div>
        """, unsafe_allow_html=True)

        pages = [
            "🏠 Command Center",
            "⚔️ Arsenal (Learn)",
            "🔨 Forge (Practice)",
            "🎯 Battle Quiz",
            "📊 Mission Log",
            "⚙️ Config",
        ]
        for page in pages:
            active = st.session_state.current_page == page
            if st.button(
                page,
                key=f"nav_{page}",
                use_container_width=True,
                type="primary" if active else "secondary"
            ):
                st.session_state.current_page = page
                st.rerun()

        # Quest counter
        completed = len(st.session_state.completed_quests)
        total_quests = 12
        st.markdown(f"""
        <div style='margin-top:1rem; padding:0.7rem; background:#070d14;
                    border:1px solid rgba(0,255,255,0.1); border-radius:6px;
                    font-family:"Share Tech Mono",monospace;'>
            <div style='font-size:0.65rem; color:#4a6a8a; letter-spacing:2px;'>QUESTS COMPLETE</div>
            <div style='font-size:1.1rem; color:#00ffff; font-weight:700; margin:0.2rem 0;
                        font-family:Orbitron,monospace;'>{completed} / {total_quests}</div>
            <div style='background:rgba(0,255,255,0.05); border-radius:2px; height:4px; overflow:hidden;'>
                <div style='width:{int(completed/total_quests*100)}%; height:100%;
                            background:linear-gradient(90deg,#00ffff,#00ff88);'></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div style='margin-top:0.5rem; font-family:"Share Tech Mono",monospace;
                    font-size:0.62rem; color:#2a3a4a; text-align:center;
                    padding-top:0.5rem; border-top:1px solid rgba(0,255,255,0.05);'>
            TOTAL CODE RUNS: {st.session_state.total_code_runs}<br>
            STREAK: {st.session_state.streak} DAYS
        </div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
#  PAGE 1 — COMMAND CENTER (HOME)
# ══════════════════════════════════════════════════════════════════
def page_command_center():
    # Header
    st.markdown("""
    <div style='margin-bottom:1.5rem;'>
        <div class='tac-title'>⚡ TACTICAL OS</div>
        <div class='tac-subtitle'>Python Command Center · Neural Architect Edition</div>
    </div>
    """, unsafe_allow_html=True)

    # Boot status line
    boot_msgs = [
        "CORE REACTOR: ONLINE",
        "NEURAL LINK: ESTABLISHED",
        "PYTHON ENGINE: v3.11 LOADED",
        "STREAMLIT INTERFACE: ACTIVE",
        "MEMORY BANKS: CLEAR",
        "READY FOR DEPLOYMENT"
    ]
    status_line = " · ".join([f"<span style='color:#00ff88;'>{m}</span>" for m in boot_msgs[:3]])
    st.markdown(f"""
    <div style='background:#040c18; border:1px solid rgba(0,255,255,0.1); border-radius:6px;
                padding:0.6rem 1rem; margin-bottom:1.5rem; font-family:"Share Tech Mono",monospace;
                font-size:0.72rem; overflow:hidden;'>
        {status_line} · <span style='color:#4a6a8a;'>{datetime.now().strftime("%Y.%m.%d — %H:%M:%S")}</span>
    </div>
    """, unsafe_allow_html=True)

    # Main stat strip
    c1,c2,c3,c4,c5 = st.columns(5)
    with c1:
        st.metric("⚡ TOTAL XP", f"{st.session_state.xp:,}", f"+{st.session_state.total_code_runs*10}")
    with c2:
        st.metric("🎖️ LEVEL", st.session_state.level, get_level_name(st.session_state.level))
    with c3:
        st.metric("🛡️ ARMOR", get_armor_name(st.session_state.armor_level), f"Tier {st.session_state.armor_level}")
    with c4:
        st.metric("📦 QUESTS", f"{len(st.session_state.completed_quests)}/12", "Completed")
    with c5:
        st.metric("💻 CODE RUNS", st.session_state.total_code_runs, "Total Executions")

    st.divider()

    col_left, col_right = st.columns([3, 2])

    with col_left:
        st.markdown("<div class='tac-section-header'>MISSION BRIEFING</div>", unsafe_allow_html=True)
        st.markdown("""
        <div class='panel-card'>
            <div style='font-family:Orbitron,monospace; font-size:0.9rem; color:#00ffff;
                        margin-bottom:0.8rem; letter-spacing:2px;'>OPERATION: PYTHON ASCENSION</div>
            <div style='font-family:Rajdhani,sans-serif; font-size:1rem; color:#8ab4cc;
                        line-height:1.7;'>
                You are a field operative learning to weaponize Python — the most powerful
                programming language on the battlefield. Every concept you master is a new
                weapon component fitted to your tactical rifle.<br><br>
                Your <strong style='color:#00ffff;'>Command Center</strong> is now live.
                Navigate the Arsenal to study your weapons. Enter the Forge to build them.
                Pass the Battle Quiz to earn XP and level your armor.
            </div>
            <div style='margin-top:1rem; display:flex; gap:0.5rem; flex-wrap:wrap;'>
                <span class='concept-badge'>Python Foundations</span>
                <span class='concept-badge badge-green'>Streamlit UI</span>
                <span class='concept-badge badge-amber'>Data Structures</span>
                <span class='concept-badge badge-purple'>OOP Classes</span>
                <span class='concept-badge badge-red'>Algorithms</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div class='tac-section-header'>PYTHON WEAPON RACK</div>", unsafe_allow_html=True)

        weapons = [
            ("🔩", "Variables",     "The Ammo Magazine",      "Store any value. Your RAM clip.", "#00ffff",  "q1" in st.session_state.completed_quests),
            ("📦", "Data Types",    "The Bullet Type Arsenal","int, str, bool, float — 4 rounds.", "#00ff88", "q2" in st.session_state.completed_quests),
            ("🔀", "If/Else Logic", "The Trigger Mechanism",  "Decision engine. Shoot or hold.", "#ffaa00",  "q3" in st.session_state.completed_quests),
            ("🔁", "Loops",         "Rapid Fire Mode",        "for/while — automatic until empty.", "#bf00ff","q4" in st.session_state.completed_quests),
            ("⚡", "Functions",     "Special Combat Ability", "Reusable skill. Deploy anywhere.", "#00ffff",  "q5" in st.session_state.completed_quests),
            ("🏛️","Classes",        "Character Template",     "Blueprint for any object/entity.", "#00ff88",  "q6" in st.session_state.completed_quests),
            ("📚", "Lists/Dicts",   "The Tactical Backpack",  "Store squads of data, O(1) lookup.", "#ffaa00","q7" in st.session_state.completed_quests),
            ("🌐", "Streamlit UI",  "The Command Interface",  "Turn Python into a live dashboard.", "#ff003c", "q8" in st.session_state.completed_quests),
        ]

        for icon, name, subtitle, desc, color, done in weapons:
            status_icon = "✅" if done else "🔒"
            status_color = "#00ff88" if done else "#4a6a8a"
            st.markdown(f"""
            <div style='background:#070d14; border:1px solid rgba(0,255,255,0.08);
                        border-left:3px solid {color}; border-radius:6px;
                        padding:0.6rem 1rem; margin:0.3rem 0; display:flex;
                        align-items:center; justify-content:space-between;'>
                <div style='display:flex; align-items:center; gap:0.8rem;'>
                    <span style='font-size:1.2rem;'>{icon}</span>
                    <div>
                        <div style='font-family:Orbitron,monospace; font-size:0.75rem;
                                    color:{color}; letter-spacing:1px;'>{name}</div>
                        <div style='font-family:"Share Tech Mono",monospace; font-size:0.65rem;
                                    color:#4a6a8a;'>{subtitle} · {desc}</div>
                    </div>
                </div>
                <span style='font-size:0.9rem;'>{status_icon}</span>
            </div>
            """, unsafe_allow_html=True)

    with col_right:
        st.markdown("<div class='tac-section-header'>PLAYER CONFIG</div>", unsafe_allow_html=True)
        st.markdown("""
        <div class='panel-card'>
            <div style='font-family:"Share Tech Mono",monospace; font-size:0.7rem;
                        color:#4a6a8a; letter-spacing:2px; margin-bottom:0.8rem;'>
                SET YOUR OPERATIVE NAME
            </div>
        """, unsafe_allow_html=True)

        new_name = st.text_input(
            "Operative Name",
            value=st.session_state.player_name,
            label_visibility="collapsed",
            placeholder="Enter your operative name..."
        )
        if new_name != st.session_state.player_name:
            st.session_state.player_name = new_name.upper()
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='tac-section-header'>SYSTEM STATUS</div>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class='panel-card'>
            <div style='font-family:"Share Tech Mono",monospace; font-size:0.72rem;
                        line-height:2; color:#4a6a8a;'>
                <div style='display:flex; justify-content:space-between;'>
                    <span>PYTHON VERSION</span>
                    <span style='color:#00ff88;'>3.11.x ✓</span>
                </div>
                <div style='display:flex; justify-content:space-between;'>
                    <span>STREAMLIT</span>
                    <span style='color:#00ff88;'>ONLINE ✓</span>
                </div>
                <div style='display:flex; justify-content:space-between;'>
                    <span>NEURAL LINK</span>
                    <span style='color:#00ffff;'>ACTIVE ✓</span>
                </div>
                <div style='display:flex; justify-content:space-between;'>
                    <span>XP ENGINE</span>
                    <span style='color:#00ffff;'>RUNNING ✓</span>
                </div>
                <div style='display:flex; justify-content:space-between;'>
                    <span>COMBAT MODE</span>
                    <span style='color:#ffaa00;'>PRO BOOTCAMP</span>
                </div>
                <div style='display:flex; justify-content:space-between;'>
                    <span>THREAT LEVEL</span>
                    <span style='color:#ff003c;'>{'HIGH' if st.session_state.level < 5 else 'MEDIUM'}</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div class='tac-section-header'>QUICK ACTIONS</div>", unsafe_allow_html=True)

        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("⚡ BOOT DRILL", use_container_width=True):
                add_xp(10, "Boot drill")
                st.success("⚡ +10 XP — System refreshed!")
                time.sleep(0.5)
                st.rerun()
        with col_b:
            if st.button("🔫 FIRE AMMO", use_container_width=True):
                if st.session_state.ammo > 0:
                    st.session_state.ammo -= 1
                    st.session_state.health = max(0, st.session_state.health - random.randint(0,2))
                    st.rerun()
                else:
                    st.error("❌ OUT OF AMMO — RELOAD!")

        col_c, col_d = st.columns(2)
        with col_c:
            if st.button("💊 MEDKIT", use_container_width=True):
                st.session_state.health = min(100, st.session_state.health + 25)
                st.session_state.ammo = min(50, st.session_state.ammo + 10)
                add_xp(5, "Medkit")
                st.rerun()
        with col_d:
            if st.button("🔄 RESET", use_container_width=True):
                for key in list(st.session_state.keys()):
                    del st.session_state[key]
                st.rerun()

        # SFX description
        st.markdown("""
        <div class='sfx-box' style='margin-top:1rem;'>
            🔊 SFX: Deep hydraulic HISSS as the dashboard loads.
            Each metric tile drops with a magnetic CLUNK.
            The system hum sustains at 40Hz — you feel it.
        </div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
#  PAGE 2 — ARSENAL (LEARN)
# ══════════════════════════════════════════════════════════════════
def page_arsenal():
    st.markdown("""
    <div class='tac-title' style='font-size:2rem;'>⚔️ ARSENAL</div>
    <div class='tac-subtitle'>Python Weapon Components — Study Each Before Equipping</div>
    """, unsafe_allow_html=True)

    lessons = {
        "🔩 Variables — The Ammo Magazine": "variables",
        "📦 Data Types — The Bullet Arsenal": "datatypes",
        "🔀 If/Else — The Trigger Logic": "conditionals",
        "🔁 Loops — Rapid Fire Mode": "loops",
        "⚡ Functions — Combat Special Ability": "functions",
        "🏛️ Classes — Character Templates": "classes",
        "📚 Lists & Dicts — The Tactical Backpack": "collections",
        "🌐 Streamlit — Build the Command Dashboard": "streamlit",
    }

    selected = st.selectbox(
        "SELECT WEAPON TO STUDY",
        list(lessons.keys()),
        label_visibility="collapsed"
    )

    st.divider()

    lesson_key = lessons[selected]

    if lesson_key == "variables":
        render_lesson_variables()
    elif lesson_key == "datatypes":
        render_lesson_datatypes()
    elif lesson_key == "conditionals":
        render_lesson_conditionals()
    elif lesson_key == "loops":
        render_lesson_loops()
    elif lesson_key == "functions":
        render_lesson_functions()
    elif lesson_key == "classes":
        render_lesson_classes()
    elif lesson_key == "collections":
        render_lesson_collections()
    elif lesson_key == "streamlit":
        render_lesson_streamlit()

    # XP gain on studying
    if st.button("✅ MARK AS STUDIED — CLAIM XP", use_container_width=True):
        quest_id = f"study_{lesson_key}"
        if quest_id not in st.session_state.completed_quests:
            st.session_state.completed_quests.append(quest_id)
            add_xp(50, f"Studied {lesson_key}")
            if lesson_key not in st.session_state.concepts_learned:
                st.session_state.concepts_learned.append(lesson_key)
            st.success(f"⚡ +50 XP EARNED — {lesson_key.upper()} MASTERED!")
        else:
            st.info("Already studied. No additional XP — earn it in the Forge.")


def render_lesson_variables():
    st.markdown("<div class='tac-section-header'>INTEL BRIEF — THE DATA MEMORY CELL</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class='panel-card'>
        <div style='font-family:Orbitron,monospace; color:#00ffff; font-size:0.85rem;
                    letter-spacing:2px; margin-bottom:0.8rem;'>
            THE WEAPON ATTACHMENT METAPHOR
        </div>
        <div style='font-family:Rajdhani,sans-serif; font-size:1rem; color:#8ab4cc; line-height:1.8;'>
            Imagine a rifle with a <strong style='color:#00ffff;'>Picatinny Rail</strong> on top.
            The rail is a <em>named slot</em>. It holds nothing by itself — but you can click a
            Red Dot Sight onto it. Tomorrow, swap it for a 4x Scope. The rail doesn't care.
            <br><br>
            <strong style='color:#00ff88;'>A Variable IS that Picatinny Rail.</strong>
            It is a named container in your computer's RAM that holds any value you give it.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='sfx-box'>
        🔊 SFX WHEN VARIABLE LOADS: A single metallic TINK — like a brass shell casing
        set upright on a steel table. Short. Precise. Intentional.
        The RAM chip physically burns a named slot with each assignment.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='tac-section-header'>THE 4 AMMO TYPES</div>", unsafe_allow_html=True)

    col1,col2,col3,col4 = st.columns(4)
    types = [
        ("INTEGER","Whole number\nBullet counter","health = 100\nammo = 47","#00ffff"),
        ("STRING", "Text data\nName plate","name = 'Sanjay'\ncallsign = 'Ghost'","#00ff88"),
        ("BOOLEAN","ON/OFF switch\nHeart monitor","is_alive = True\nshield_up = False","#ffaa00"),
        ("FLOAT",  "Decimal number\nArmor rating","armor = 3.5\nspeed = 12.7","#bf00ff"),
    ]
    for col,(t,desc,ex,color) in zip([col1,col2,col3,col4],types):
        with col:
            st.markdown(f"""
            <div style='background:#070d14; border:1px solid {color}30; border-top:2px solid {color};
                        border-radius:6px; padding:0.8rem; text-align:center;'>
                <div style='font-family:Orbitron,monospace; font-size:0.75rem; color:{color};
                            letter-spacing:2px;'>{t}</div>
                <div style='font-family:Rajdhani,sans-serif; font-size:0.8rem; color:#4a6a8a;
                            margin:0.4rem 0; white-space:pre-line;'>{desc}</div>
                <div style='background:#0a1525; border-radius:4px; padding:0.4rem;
                            font-family:"Share Tech Mono",monospace; font-size:0.7rem;
                            color:{color}; white-space:pre;'>{ex}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div class='tac-section-header'>⚙️ INTEL DRILL 01 — FORGE YOUR FIRST VARIABLES</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='intel-box'>
        🎯 OBJECTIVE: Create the 5 core player stat variables.
        Each one is a Picatinny Rail being fitted with an attachment.
        After loading — your RAM holds 5 active data slots.
    </div>
    """, unsafe_allow_html=True)

    st.code("""
# ═══════════════════════════════════════════════
# TACTICAL OS — Intel Drill 01
# LOADING THE CHAMBER: Your First 5 Variables
# ═══════════════════════════════════════════════

# STRING — The Name Plate (text, always in quotes)
player_name = "Sanjay"

# INTEGER — The Health Monitor (whole number, no quotes)
health = 100

# INTEGER — The Ammo Counter
ammo = 47

# BOOLEAN — The Heartbeat Switch (True/False, capital first letter)
is_alive = True

# FLOAT — The Armor Rating (decimal precision)
armor_level = 3.5

# ── FIRE ALL VARIABLES TO TERMINAL ──────────────
print(f"OPERATIVE : {player_name}")
print(f"HEALTH    : {health} HP")
print(f"AMMO      : {ammo} rounds")
print(f"STATUS    : {'ALIVE' if is_alive else 'KIA'}")
print(f"ARMOR     : Level {armor_level}")

# ── MATH DIRECTLY ON VARIABLES ──────────────────
ammo = ammo - 3   # Fire 3 rounds — RAM overwrites: 47 → 44
print(f"\\nAfter burst fire: {ammo} rounds remaining")
    """, language="python")

    st.markdown("""
    <div class='visual-box'>
        👁️ VISUAL: "Sanjay" materializes in the terminal — not typed, STAMPED.
        Like a dog tag being embossed. Each number pulses once in green, then holds
        steady — like a flatline becoming a heartbeat. "44" slams in from the right
        as the round counter updates. Amber glow. Satisfying.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='alert-box'>
        ⚠️ LAW REMINDER — The 4 Laws of the Rail:<br>
        1. NAME IT CLEARLY: player_health not x<br>
        2. ONE = is ASSIGNMENT. Two == is COMPARISON<br>
        3. RAILS OVERWRITE: health=100 then health=75 destroys 100 forever<br>
        4. QUOTES = TEXT. No quotes = number or keyword
    </div>
    """, unsafe_allow_html=True)


def render_lesson_datatypes():
    st.markdown("<div class='tac-section-header'>INTEL BRIEF — THE BULLET TYPE ARSENAL</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='panel-card'>
        <div style='font-family:Rajdhani,sans-serif; font-size:1rem; color:#8ab4cc; line-height:1.8;'>
            Not all ammo is the same. A shotgun shell won't fit in a pistol mag.
            In Python, every piece of data has a <strong style='color:#00ffff;'>Type</strong>
            — and the type determines what you can do with it.
            Mixing types incorrectly causes a <strong style='color:#ff003c;'>SYSTEM MALFUNCTION.</strong>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.code("""
# ═══════════════════════════════════════════════
# TACTICAL OS — Data Types Arsenal
# ═══════════════════════════════════════════════

# ── TYPE CHECKING ─────────────────────────────
health = 100
print(type(health))        # <class 'int'>

name = "Sanjay"
print(type(name))          # <class 'str'>

is_alive = True
print(type(is_alive))      # <class 'bool'>

speed = 12.7
print(type(speed))         # <class 'float'>

# ── TYPE CASTING — The Universal Adapter ──────
# "47" is TEXT. 47 is a NUMBER. They are different weapons.
text_ammo = "47"           # String — cannot do math on this
real_ammo = int(text_ammo) # Cast to integer — NOW you can fire
print(real_ammo + 3)       # 50 ✅

# Cast integer to string (for display)
display_health = "HP: " + str(health)
print(display_health)      # HP: 100 ✅

# ── SYSTEM MALFUNCTION DEMO ───────────────────
# "47" + 3  →  ❌ TypeError: can only concatenate str to str
# Fix:  int("47") + 3  →  ✅ 50
    """, language="python")

    st.markdown("""
    <div class='sfx-box'>
        🔊 SFX: A GLASS-SHATTERING tone when types collide — sharp, cold, immediate.
        Then a soft PING as int() casts the string and the error dissolves.
        The terminal goes green. Weapon compatible.
    </div>
    """, unsafe_allow_html=True)


def render_lesson_conditionals():
    st.markdown("<div class='tac-section-header'>INTEL BRIEF — THE TRIGGER MECHANISM</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='panel-card'>
        <div style='font-family:Rajdhani,sans-serif; font-size:1rem; color:#8ab4cc; line-height:1.8;'>
            The trigger on your rifle does not fire blindly. It waits for
            <strong style='color:#00ffff;'>a condition to be true</strong> — finger pressure above threshold —
            THEN it fires. If/Else is Python's trigger mechanism.
            It makes your code <em>think</em> before it acts.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.code("""
# ═══════════════════════════════════════════════
# TACTICAL OS — If/Else Trigger Mechanism
# ═══════════════════════════════════════════════

health = 35
ammo   = 5
shield = False

# ── SINGLE TRIGGER ────────────────────────────
if health < 50:
    print("WARNING: LOW HEALTH — SEEK COVER!")

# ── DOUBLE TRIGGER (if/else) ──────────────────
if ammo > 10:
    print("WEAPONS HOT — ENGAGE!")
else:
    print("LOW AMMO — FALL BACK!")

# ── TRIPLE TRIGGER (if/elif/else) ─────────────
if health > 75:
    status = "OPTIMAL"
elif health > 40:
    status = "CAUTION"
elif health > 15:
    status = "CRITICAL"
else:
    status = "SYSTEM FAILURE — EVACUATE"

print(f"OPERATIVE STATUS: {status}")

# ── NESTED TRIGGERS ───────────────────────────
if health > 0:
    if ammo > 0:
        print("ENGAGE TARGET")
    else:
        print("SWITCH TO MELEE")
else:
    print("OPERATIVE DOWN")

# ── COMBAT LOGIC: AND / OR ────────────────────
if health < 30 and ammo < 10:
    print("CRITICAL SITUATION — REQUEST BACKUP")

if shield or health > 50:
    print("SUFFICIENT PROTECTION — ADVANCE")
    """, language="python")


def render_lesson_loops():
    st.markdown("<div class='tac-section-header'>INTEL BRIEF — RAPID FIRE MODE</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='panel-card'>
        <div style='font-family:Rajdhani,sans-serif; font-size:1rem; color:#8ab4cc; line-height:1.8;'>
            A loop is your rifle switched to <strong style='color:#ff003c;'>full-auto.</strong>
            Instead of pulling the trigger once per instruction, the code repeats itself
            automatically until the magazine is empty or the condition changes.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.code("""
# ═══════════════════════════════════════════════
# TACTICAL OS — Rapid Fire Mode (Loops)
# ═══════════════════════════════════════════════

# ── FOR LOOP — Fires EXACTLY N times ──────────
ammo = 5
print("Engaging full-auto mode...")
for shot in range(ammo):
    print(f"  ROUND {shot+1} — FIRED")
print("Magazine empty.")

# ── LOOP OVER A LIST — Process every item ─────
squad = ["Ghost", "Ranger", "Viper", "Shadow"]
for operative in squad:
    print(f"  {operative}: READY FOR DEPLOYMENT")

# ── WHILE LOOP — Fires UNTIL condition false ──
health = 100
enemy_hp = 60
round_count = 0

while enemy_hp > 0 and health > 0:
    damage = 15
    enemy_hp -= damage
    round_count += 1
    print(f"  Hit {round_count}: Enemy HP → {max(0, enemy_hp)}")

print(f"TARGET NEUTRALIZED in {round_count} rounds.")

# ── BREAK — Emergency cease-fire ──────────────
for i in range(100):
    if i == 5:
        print(f"CEASE FIRE at round {i}")
        break

# ── CONTINUE — Skip one round ─────────────────
for i in range(6):
    if i == 3:
        continue   # Jam on round 3 — skip it
    print(f"  Fired round {i}")
    """, language="python")

    st.markdown("""
    <div class='sfx-box'>
        🔊 SFX: TAK-TAK-TAK-TAK — rapid mechanical clinks as each loop iteration fires.
        CLICK on break (cease fire). WHIR as continue spins the chamber past a dud round.
    </div>
    """, unsafe_allow_html=True)


def render_lesson_functions():
    st.markdown("<div class='tac-section-header'>INTEL BRIEF — SPECIAL COMBAT ABILITY</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='panel-card'>
        <div style='font-family:Rajdhani,sans-serif; font-size:1rem; color:#8ab4cc; line-height:1.8;'>
            In Free Fire, Alok's ability "Drop the Beat" heals nearby allies.
            You press ONE button — complex healing logic executes automatically.
            You don't re-code it every time. <strong style='color:#00ffff;'>Functions work exactly like that.</strong>
            Define once. Deploy anywhere. Instantly.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.code("""
# ═══════════════════════════════════════════════
# TACTICAL OS — Special Combat Abilities (Functions)
# ═══════════════════════════════════════════════

# ── DEFINE THE ABILITY (blueprint) ────────────
def drop_the_beat(health, heal_amount=25):
    \"\"\"
    Alok's ability — heals the operative.
    Parameters = loadout config for this skill.
    Returns = the new stat value.
    \"\"\"
    new_health = min(100, health + heal_amount)
    print(f"💊 HEAL ACTIVATED: {health} → {new_health} HP")
    return new_health

# ── DEPLOY THE ABILITY (call it) ──────────────
current_hp = 45
current_hp = drop_the_beat(current_hp)        # Default 25 heal
current_hp = drop_the_beat(current_hp, 40)    # Full medkit: 40 heal

# ── MULTIPLE RETURNS ──────────────────────────
def combat_assessment(health, ammo, enemies):
    if health <= 0:
        return "KIA", 0
    if ammo == 0:
        return "RETREATING", health - 10
    damage_per_enemy = 20
    total_damage = enemies * damage_per_enemy
    new_hp = health - total_damage
    return "ENGAGED", max(0, new_hp)

result, new_hp = combat_assessment(80, 10, 3)
print(f"STATUS: {result} | HP AFTER: {new_hp}")

# ── LAMBDA — Micro-ability (one-liner function) ──
calculate_dps = lambda damage, rate: damage * rate
print(f"DPS: {calculate_dps(45, 8.5):.1f}")
    """, language="python")


def render_lesson_classes():
    st.markdown("<div class='tac-section-header'>INTEL BRIEF — CHARACTER TEMPLATES (OOP)</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='panel-card'>
        <div style='font-family:Rajdhani,sans-serif; font-size:1rem; color:#8ab4cc; line-height:1.8;'>
            In every game, a Character Template defines what a soldier CAN have
            (health, ammo, name) and what they CAN DO (shoot, heal, move).
            Python Classes are identical — a blueprint you can stamp out
            into hundreds of unique instances.
            <strong style='color:#00ffff;'>Class = Template. Object = The actual soldier.</strong>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.code("""
# ═══════════════════════════════════════════════
# TACTICAL OS — Character Templates (Classes)
# ═══════════════════════════════════════════════

class Operative:
    \"\"\"
    Character Template for every soldier in the system.
    __init__ = The 'Spawn' function. Runs when created.
    self     = The specific instance ('this soldier').
    \"\"\"

    # Class variable — shared by ALL operatives
    faction = "TACTICAL OS CORPS"

    def __init__(self, name, health=100, ammo=47):
        # Instance variables — unique to EACH operative
        self.name   = name
        self.health = health
        self.ammo   = ammo
        self.alive  = True
        self.kills  = 0
        print(f"[SPAWN] {self.name} deployed. HP:{health} AMMO:{ammo}")

    def shoot(self, target_hp, rounds=3):
        \"\"\"Combat Special Ability — Engage target\"\"\"
        if self.ammo < rounds:
            print(f"{self.name}: INSUFFICIENT AMMO — {self.ammo} left")
            return target_hp
        damage = rounds * 15
        self.ammo -= rounds
        new_hp = max(0, target_hp - damage)
        if new_hp == 0:
            self.kills += 1
            print(f"{self.name}: TARGET DOWN. Kills: {self.kills}")
        return new_hp

    def heal(self, amount=25):
        \"\"\"Medkit ability\"\"\"
        self.health = min(100, self.health + amount)
        print(f"{self.name}: HP restored to {self.health}")

    def status(self):
        return f"{self.name} | HP:{self.health} | AMMO:{self.ammo} | K:{self.kills}"

# ── DEPLOY OPERATIVES FROM TEMPLATE ───────────
ghost  = Operative("Ghost",  health=85, ammo=30)
viper  = Operative("Viper",  health=100, ammo=47)
ranger = Operative("Ranger", health=60, ammo=15)

# ── EXECUTE THEIR ABILITIES ───────────────────
enemy_hp = 100
enemy_hp = ghost.shoot(enemy_hp, rounds=5)
enemy_hp = viper.shoot(enemy_hp)
viper.heal()

print("\\n── SQUAD STATUS ──")
for op in [ghost, viper, ranger]:
    print(op.status())
    """, language="python")

    st.markdown("""
    <div class='visual-box'>
        👁️ VISUAL: Each 'Operative' object materializes on screen like a player card
        dropping from a loot box — name glows, health bar pulses, ammo counter ticks up.
        Three unique soldiers from ONE template. That's the power of Classes.
    </div>
    """, unsafe_allow_html=True)


def render_lesson_collections():
    st.markdown("<div class='tac-section-header'>INTEL BRIEF — THE TACTICAL BACKPACK (Lists & Dicts)</div>", unsafe_allow_html=True)

    st.code("""
# ═══════════════════════════════════════════════
# TACTICAL OS — Lists & Dictionaries (Collections)
# ═══════════════════════════════════════════════

# ── LIST — Ordered Squad Roster ───────────────
squad = ["Ghost", "Viper", "Ranger", "Shadow"]

squad.append("Cipher")         # Add new member
squad.remove("Ranger")         # Remove by name
print(f"Squad: {squad}")
print(f"Leader: {squad[0]}")   # Index access: O(1)

# Sort by length (like ranking by kill count)
squad.sort(key=len)
print(f"Sorted: {squad}")

# ── DICTIONARY — The Intel Database ───────────
# HashMap: Key → Value. O(1) lookup (instant).
# Key = the label. Value = the data.
player_stats = {
    "name":         "Ghost",
    "health":       85,
    "ammo":         30,
    "kills":        7,
    "is_alive":     True,
    "loadout":      ["M4A1", "Desert Eagle", "Flashbang"]
}

# Access by key — instant O(1) lookup
print(player_stats["name"])        # Ghost
print(player_stats["loadout"][0])  # M4A1

# Update a value
player_stats["kills"] += 1
player_stats["health"] = max(0, player_stats["health"] - 20)

# ── DICT OF DICTS — Full Squad Database ───────
squad_db = {
    "Ghost":  {"hp": 85, "ammo": 30, "role": "Sniper"},
    "Viper":  {"hp": 100,"ammo": 47, "role": "Assault"},
    "Cipher": {"hp": 70, "ammo": 15, "role": "Hacker"},
}

# Iterate over all operatives — data-driven test style
for name, stats in squad_db.items():
    status = "COMBAT READY" if stats["hp"] > 50 else "MEDEVAC NEEDED"
    print(f"  {name} [{stats['role']}]: {status}")
    """, language="python")


def render_lesson_streamlit():
    st.markdown("<div class='tac-section-header'>INTEL BRIEF — BUILD YOUR COMMAND DASHBOARD</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='panel-card'>
        <div style='font-family:Rajdhani,sans-serif; font-size:1rem; color:#8ab4cc; line-height:1.8;'>
            Streamlit turns your Python code into a <strong style='color:#00ffff;'>live web interface</strong>
            without HTML, CSS, or JavaScript. Every Python variable becomes a visual element.
            Every function becomes a button. Your code <em>becomes</em> the Command Center.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.code("""
# ═══════════════════════════════════════════════
# TACTICAL OS — Full Streamlit Command Center
# Run: streamlit run app.py
# ═══════════════════════════════════════════════

import streamlit as st

# ── PAGE CONFIGURATION ─────────────────────────
st.set_page_config(
    page_title="Tactical OS",
    page_icon="⚡",
    layout="wide"
)

# ── PLAYER DATA ───────────────────────────────
player = {"name":"Ghost","health":85,"ammo":30,"kills":7}

# ── HEADER ────────────────────────────────────
st.title("⚡ TACTICAL OS COMMAND CENTER")
st.caption(f"OPERATIVE: {player['name']}")
st.divider()

# ── METRIC TILES (auto-styled cards) ──────────
col1, col2, col3 = st.columns(3)
col1.metric("🩸 HEALTH", f"{player['health']} HP", "-15 (last contact)")
col2.metric("🔫 AMMO",   f"{player['ammo']} RDS",  "-3 (burst fire)")
col3.metric("💀 KILLS",  player['kills'],            "+1 (confirmed)")

# ── INTERACTIVE BUTTON ────────────────────────
if st.button("💊 APPLY MEDKIT"):
    player['health'] = min(100, player['health'] + 25)
    st.success(f"HEALED → {player['health']} HP")

# ── SIDEBAR (The Tactical Backpack) ───────────
with st.sidebar:
    st.header("⚙️ CONFIG")
    player['name'] = st.text_input("Operative Name", player['name'])
    player['health'] = st.slider("Health", 0, 100, player['health'])

# ── CHARTS ────────────────────────────────────
import random
kill_history = [random.randint(1,8) for _ in range(10)]
st.line_chart(kill_history)

# ── DATA TABLE ────────────────────────────────
squad_data = {
    "Name":   ["Ghost","Viper","Ranger"],
    "HP":     [85, 100, 60],
    "Status": ["Active","Active","Wounded"]
}
st.dataframe(squad_data, use_container_width=True)
    """, language="python")

    st.markdown("""
    <div class='sfx-box'>
        🔊 SFX: When streamlit run fires — a server WHIRR spins up.
        Browser tab opens with a hydraulic HISSSS. Each st.metric tile
        drops with a magnetic CHUNK. Dashboard: LIVE. System: ONLINE.
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
#  PAGE 3 — FORGE (INTERACTIVE PRACTICE)
# ══════════════════════════════════════════════════════════════════
def page_forge():
    st.markdown("""
    <div class='tac-title' style='font-size:2rem;'>🔨 THE FORGE</div>
    <div class='tac-subtitle'>Write · Test · Deploy — Every line is a weapon component</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='intel-box' style='margin:1rem 0;'>
        🎯 FORGE RULES: Write code in the editor below.
        Modify the variables. See your Command Dashboard update live.
        Each successful run earns XP and upgrades your armor.
    </div>
    """, unsafe_allow_html=True)

    drill_choice = st.selectbox(
        "LOAD DRILL TEMPLATE",
        [
            "🔩 Drill 01 — Variable Loading",
            "📦 Drill 02 — Data Type Casting",
            "🔀 Drill 03 — Combat Logic",
            "🔁 Drill 04 — Rapid Fire Loop",
            "⚡ Drill 05 — Function Deployment",
            "🏛️ Drill 06 — Class Instantiation",
            "📚 Drill 07 — Squad Dictionary",
            "🌐 Drill 08 — Live Dashboard Build",
        ],
        label_visibility="collapsed"
    )

    drill_templates = {
        "🔩 Drill 01 — Variable Loading": """# DRILL 01 — VARIABLE LOADING
# Equip your 5 stat rails with ammunition

player_name  = "YOUR_NAME_HERE"   # ← Change this
health       = 100                # ← Your starting HP
ammo         = 47                 # ← Starting rounds
is_alive     = True               # ← Boolean switch
armor_level  = 1.0                # ← Float rating

# Fire stats to terminal
print(f"=== OPERATIVE STATS ===")
print(f"NAME   : {player_name}")
print(f"HEALTH : {health} HP")
print(f"AMMO   : {ammo} rounds")
print(f"STATUS : {'ALIVE' if is_alive else 'KIA'}")
print(f"ARMOR  : Level {armor_level}")

# Math on variables
ammo = ammo - 5
health = health - 10
print(f"\\nAfter engagement: {ammo} rounds | {health} HP")""",

        "📦 Drill 02 — Data Type Casting": """# DRILL 02 — TYPE CASTING
# Convert between bullet types

text_health = "75"     # String — can't do math yet
real_health = int(text_health)  # Cast to int

text_ammo   = "30.5"
real_ammo   = float(text_ammo)  # Cast to float

player_id   = 99
id_label    = "ID-" + str(player_id)  # Cast to string

print(f"Health (int)  : {real_health + 25}")
print(f"Ammo (float)  : {real_ammo + 1.5}")
print(f"ID (str)      : {id_label}")
print(f"Types: {type(real_health)} | {type(real_ammo)} | {type(id_label)}")""",

        "🔀 Drill 03 — Combat Logic": """# DRILL 03 — COMBAT DECISION ENGINE
health = 35
ammo   = 4
enemies = 3

print("=== TACTICAL ASSESSMENT ===")

if health > 75:
    hp_status = "OPTIMAL"
elif health > 40:
    hp_status = "CAUTION"
elif health > 15:
    hp_status = "CRITICAL"
else:
    hp_status = "EVACUATION REQUIRED"

print(f"HP STATUS : {hp_status}")

if ammo >= enemies * 3:
    print("ENGAGE: Sufficient ammo for all targets")
elif ammo > 0:
    print(f"PARTIAL ENGAGE: {ammo} rounds for {enemies} enemies — pick targets")
else:
    print("MELEE ONLY: No ammo remaining")

if health < 30 and ammo < 5:
    print("\\n⚠️ CRITICAL SITUATION — REQUEST IMMEDIATE BACKUP")""",

        "🔁 Drill 04 — Rapid Fire Loop": """# DRILL 04 — RAPID FIRE MODE
import time

squad = ["Ghost", "Viper", "Ranger", "Shadow", "Cipher"]

print("=== SQUAD ROLL CALL ===")
for i, operative in enumerate(squad, 1):
    print(f"  {i}. {operative}: READY")

print("\\n=== SIMULATING COMBAT ===")
ammo = 10
enemy_hp = 80
round_num = 0

while enemy_hp > 0 and ammo > 0:
    damage = 12
    enemy_hp -= damage
    ammo -= 1
    round_num += 1
    print(f"  Round {round_num}: -{damage} dmg | Enemy: {max(0,enemy_hp)} HP | Ammo: {ammo}")

if enemy_hp <= 0:
    print(f"\\n✅ TARGET DOWN — {round_num} rounds fired")
else:
    print(f"\\n❌ AMMO DEPLETED — Enemy at {enemy_hp} HP")""",

        "⚡ Drill 05 — Function Deployment": """# DRILL 05 — SPECIAL ABILITIES (Functions)

def assess_situation(health, ammo, enemies):
    \"\"\"Returns tactical recommendation\"\"\"
    if health <= 0:
        return "ABORT MISSION"
    danger_score = (enemies * 20) - health - (ammo * 2)
    if danger_score < 0:
        return "ENGAGE — Favorable odds"
    elif danger_score < 30:
        return "PROCEED WITH CAUTION"
    else:
        return "FALL BACK — Request backup"

def heal(current_hp, medkits=1):
    heal_amount = medkits * 25
    new_hp = min(100, current_hp + heal_amount)
    healed = new_hp - current_hp
    return new_hp, healed

def reload(current_ammo, mag_size=30):
    new_ammo = current_ammo + mag_size
    return new_ammo

# ── DEPLOY ────────────────────────────
hp, ammo = 40, 8
rec = assess_situation(hp, ammo, 3)
print(f"ASSESSMENT : {rec}")

hp, gained = heal(hp, medkits=2)
print(f"AFTER HEAL : {hp} HP (+{gained})")

ammo = reload(ammo)
print(f"RELOADED   : {ammo} rounds")

rec2 = assess_situation(hp, ammo, 3)
print(f"REASSESS   : {rec2}")""",

        "🏛️ Drill 06 — Class Instantiation": """# DRILL 06 — CHARACTER TEMPLATE

class Operative:
    faction = "TACTICAL CORPS"

    def __init__(self, name, role, health=100, ammo=30):
        self.name   = name
        self.role   = role
        self.health = health
        self.ammo   = ammo
        self.kills  = 0

    def engage(self, target_hp):
        if self.ammo <= 0:
            print(f"{self.name}: OUT OF AMMO")
            return target_hp
        damage = 20
        self.ammo -= 2
        new_hp = max(0, target_hp - damage)
        if new_hp == 0:
            self.kills += 1
        print(f"{self.name} fires → Target: {new_hp} HP | Ammo left: {self.ammo}")
        return new_hp

    def __repr__(self):
        return f"[{self.role}] {self.name} | HP:{self.health} | K:{self.kills}"

# Spawn 3 operatives from ONE template
ghost  = Operative("Ghost",  "Sniper",  85, 20)
viper  = Operative("Viper",  "Assault", 100, 47)
cipher = Operative("Cipher", "Hacker",  70, 10)

target = 100
for op in [ghost, viper, cipher]:
    target = op.engage(target)

print("\\n── FINAL SQUAD STATUS ──")
for op in [ghost, viper, cipher]:
    print(op)""",

        "📚 Drill 07 — Squad Dictionary": """# DRILL 07 — TACTICAL DATABASE (Dict)

# Build the intel database
squad_intel = {
    "Ghost":  {"hp":85, "ammo":20, "role":"Sniper",  "active":True},
    "Viper":  {"hp":100,"ammo":47, "role":"Assault", "active":True},
    "Ranger": {"hp":60, "ammo":15, "role":"Medic",   "active":True},
    "Cipher": {"hp":70, "ammo":10, "role":"Hacker",  "active":False},
}

print("=== ACTIVE SQUAD ROSTER ===")
active_count = 0
for name, stats in squad_intel.items():
    if stats["active"]:
        status = "READY" if stats["hp"] > 50 else "WOUNDED"
        print(f"  {name:<8} [{stats['role']:<8}] HP:{stats['hp']:>3} | {status}")
        active_count += 1

print(f"\\nACTIVE OPERATIVES: {active_count}/{len(squad_intel)}")

# O(1) instant lookup
sniper = squad_intel["Ghost"]
print(f"\\nSNIPER INTEL: {sniper['hp']} HP | {sniper['ammo']} rounds")

# Update database
squad_intel["Ghost"]["hp"] -= 15
print(f"Ghost HP after contact: {squad_intel['Ghost']['hp']}")""",

        "🌐 Drill 08 — Live Dashboard Build": """# DRILL 08 — STREAMLIT DASHBOARD
# This one runs in Streamlit, not plain Python
# Save as app.py and run: streamlit run app.py

import streamlit as st

st.set_page_config(page_title="My Tactical OS", page_icon="⚡", layout="wide")

# ── Your personal player stats ────────────────
player = {
    "name":   "YOUR NAME",  # ← Edit this
    "health": 100,
    "ammo":   47,
    "level":  1,
}

st.title(f"⚡ {player['name']}'s Tactical OS")
st.divider()

# Live stat tiles
c1,c2,c3,c4 = st.columns(4)
c1.metric("🩸 HEALTH", f"{player['health']} HP")
c2.metric("🔫 AMMO",   f"{player['ammo']} RDS")
c3.metric("🎖️ LEVEL",  player['level'])
c4.metric("💓 STATUS", "🟢 ONLINE")

# Interactive controls
st.subheader("COMBAT CONTROLS")
col_a, col_b = st.columns(2)
with col_a:
    if st.button("💊 APPLY MEDKIT"):
        st.success("Healed +25 HP!")
with col_b:
    if st.button("🔫 FIRE 3 ROUNDS"):
        st.warning("Ammo -3")

# Chart
import random
st.subheader("KILL FEED HISTORY")
data = [random.randint(0,5) for _ in range(15)]
st.bar_chart(data)
"""
    }

    code = st.text_area(
        "CODE EDITOR",
        value=drill_templates.get(drill_choice, "# Write your code here"),
        height=320,
        label_visibility="collapsed"
    )

    col1, col2, col3 = st.columns([2,1,1])
    with col1:
        if st.button("▶️ EXECUTE CODE", use_container_width=True, type="primary"):
            st.markdown("<div class='tac-section-header'>⚡ TERMINAL OUTPUT</div>", unsafe_allow_html=True)
            import io, contextlib
            output_buffer = io.StringIO()
            try:
                with contextlib.redirect_stdout(output_buffer):
                    exec(code, {})
                terminal_output = output_buffer.getvalue()
                if terminal_output.strip():
                    lines = terminal_output.strip().split('\n')
                    formatted = '\n'.join([f"  {line}" for line in lines])
                    st.code(f">>> EXECUTION COMPLETE\n\n{formatted}\n\n>>> 0 ERRORS", language="bash")
                else:
                    st.code(">>> EXECUTION COMPLETE\n>>> No print output — code ran silently\n>>> 0 ERRORS", language="bash")
                drill_id = f"drill_{drill_choice[:6]}"
                if drill_id not in st.session_state.drills_done:
                    st.session_state.drills_done.add(drill_id)
                    add_xp(75, "Drill executed")
                    st.success(f"⚡ +75 XP — DRILL EXECUTED SUCCESSFULLY!")
                else:
                    add_xp(10, "Repeat run")
                    st.info("✅ +10 XP — Re-run bonus")

                st.markdown("""
                <div class='sfx-box'>
                    🔊 SFX: A rapid TAK-TAK as each print line fires.
                    Then a clean PING — execution complete. Zero errors.
                    The green terminal glow holds steady. Weapon functional.
                </div>
                """, unsafe_allow_html=True)

            except Exception as e:
                error_type = type(e).__name__
                st.code(f">>> ⚠️  SYSTEM MALFUNCTION DETECTED\n>>> ERROR: {error_type}\n>>> {str(e)}", language="bash")
                st.markdown(f"""
                <div class='alert-box'>
                    🚨 WARNING SIREN — ARMOR DAMAGE DETECTED<br><br>
                    <strong>MALFUNCTION TYPE:</strong> {error_type}<br><br>
                    <strong>INTEL HINTS (3 steps to repair):</strong><br>
                    1. Read the error message — the exact line number is in the stack trace<br>
                    2. Check the specific element: quotes, colons, indentation, parentheses<br>
                    3. Compare to the working template above — what's different?
                </div>
                """, unsafe_allow_html=True)
    with col2:
        if st.button("🔄 RESET DRILL", use_container_width=True):
            st.rerun()
    with col3:
        if st.button("📋 COPY HINT", use_container_width=True):
            st.info("Hint: Check syntax, indentation, and data types first.")


# ══════════════════════════════════════════════════════════════════
#  PAGE 4 — BATTLE QUIZ
# ══════════════════════════════════════════════════════════════════
def page_battle_quiz():
    st.markdown("""
    <div class='tac-title' style='font-size:2rem;'>🎯 BATTLE QUIZ</div>
    <div class='tac-subtitle'>Test your weapons knowledge — Every correct answer = +100 XP</div>
    """, unsafe_allow_html=True)

    questions = [
        {
            "id": "q1",
            "topic": "Variables",
            "question": "What does this code print?\n\nammo = 47\nammo = ammo - 3\nprint(ammo)",
            "options": ["47", "44", "3", "Error"],
            "answer": "44",
            "explanation": "ammo - 3 = 44. The rail overwrites: 47 is destroyed, 44 is burned into RAM."
        },
        {
            "id": "q2",
            "topic": "Data Types",
            "question": 'What is the type of this variable?\n\nvalue = "100"',
            "options": ["int", "float", "str", "bool"],
            "answer": "str",
            "explanation": "Quotes make it a string. int(\"100\") would make it an integer."
        },
        {
            "id": "q3",
            "topic": "If/Else",
            "question": 'What prints here?\n\nhealth = 35\nif health > 75:\n    print("OPTIMAL")\nelif health > 40:\n    print("CAUTION")\nelse:\n    print("CRITICAL")',
            "options": ["OPTIMAL", "CAUTION", "CRITICAL", "Nothing"],
            "answer": "CRITICAL",
            "explanation": "35 is not > 75 and not > 40, so we fall to else: CRITICAL."
        },
        {
            "id": "q4",
            "topic": "Loops",
            "question": "How many times does this print?\n\nfor i in range(5):\n    print(i)",
            "options": ["4 times", "5 times", "6 times", "1 time"],
            "answer": "5 times",
            "explanation": "range(5) generates 0,1,2,3,4 — five values. Five trigger pulls."
        },
        {
            "id": "q5",
            "topic": "Functions",
            "question": "What does 'return' do in a function?",
            "options": [
                "Prints the value",
                "Sends the value back to where it was called",
                "Saves to a file",
                "Loops the function"
            ],
            "answer": "Sends the value back to where it was called",
            "explanation": "return is the ability's OUTPUT — it sends data back to the caller like a mission report."
        },
        {
            "id": "q6",
            "topic": "Classes",
            "question": "In a Class, what does __init__ do?",
            "options": [
                "Destroys the object",
                "Runs when the object is created (the Spawn function)",
                "Returns a string",
                "Loops through methods"
            ],
            "answer": "Runs when the object is created (the Spawn function)",
            "explanation": "__init__ is the Spawn code. It fires the moment you create a new object from the template."
        },
        {
            "id": "q7",
            "topic": "Dictionaries",
            "question": "What is the lookup complexity of a Python dictionary?",
            "options": ["O(n)", "O(log n)", "O(1)", "O(n²)"],
            "answer": "O(1)",
            "explanation": "Dictionaries are HashMaps. They jump directly to the value by key — constant time, like speed RAM."
        },
        {
            "id": "q8",
            "topic": "Type Error",
            "question": 'Why does this FAIL?\n\nresult = "HP: " + 100',
            "options": [
                "Strings can't be long",
                "Can't concatenate str and int directly",
                "100 is too large",
                "Missing quotes around HP"
            ],
            "answer": "Can't concatenate str and int directly",
            "explanation": "Fix: \"HP: \" + str(100) — cast the int to string first. Type casting is the universal adapter."
        },
    ]

    score_key = "quiz_score_total"
    if score_key not in st.session_state:
        st.session_state[score_key] = 0

    correct_count = sum(1 for q in questions if st.session_state.quiz_scores.get(q["id"]) == "correct")
    total = len(questions)

    st.markdown(f"""
    <div style='display:flex; gap:1rem; margin-bottom:1.5rem;'>
        <div style='background:#070d14; border:1px solid rgba(0,255,136,0.2); border-radius:6px;
                    padding:0.7rem 1.2rem; font-family:"Share Tech Mono",monospace;'>
            <span style='color:#4a6a8a; font-size:0.7rem; letter-spacing:2px;'>SCORE</span><br>
            <span style='color:#00ff88; font-size:1.2rem; font-family:Orbitron,monospace;'>{correct_count} / {total}</span>
        </div>
        <div style='background:#070d14; border:1px solid rgba(0,255,255,0.2); border-radius:6px;
                    padding:0.7rem 1.2rem; font-family:"Share Tech Mono",monospace;'>
            <span style='color:#4a6a8a; font-size:0.7rem; letter-spacing:2px;'>ACCURACY</span><br>
            <span style='color:#00ffff; font-size:1.2rem; font-family:Orbitron,monospace;'>{int(correct_count/total*100)}%</span>
        </div>
        <div style='background:#070d14; border:1px solid rgba(255,170,0,0.2); border-radius:6px;
                    padding:0.7rem 1.2rem; font-family:"Share Tech Mono",monospace;'>
            <span style='color:#4a6a8a; font-size:0.7rem; letter-spacing:2px;'>XP EARNED</span><br>
            <span style='color:#ffaa00; font-size:1.2rem; font-family:Orbitron,monospace;'>{correct_count * 100}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    for i, q in enumerate(questions):
        topic_colors = {
            "Variables":"#00ffff","Data Types":"#00ff88","If/Else":"#ffaa00",
            "Loops":"#bf00ff","Functions":"#ff003c","Classes":"#00ffff",
            "Dictionaries":"#00ff88","Type Error":"#ff003c"
        }
        color = topic_colors.get(q["topic"], "#00ffff")
        status = st.session_state.quiz_scores.get(q["id"], "unanswered")

        status_display = ""
        if status == "correct":
            status_display = "✅ CORRECT"
        elif status == "wrong":
            status_display = "❌ WRONG"

        with st.expander(f"QUESTION {i+1} — [{q['topic'].upper()}]  {status_display}", expanded=(status == "unanswered")):
            st.markdown(f"""
            <div style='font-family:"Share Tech Mono",monospace; font-size:0.85rem;
                        color:#8ab4cc; background:#050e1a; border:1px solid rgba(0,255,255,0.1);
                        border-radius:6px; padding:1rem; margin-bottom:0.8rem;
                        white-space:pre-wrap;'>{q['question']}</div>
            """, unsafe_allow_html=True)

            answer_key = f"answer_{q['id']}"
            chosen = st.radio(
                "SELECT YOUR ANSWER",
                q["options"],
                key=answer_key,
                label_visibility="collapsed"
            )

            col_submit, col_clear = st.columns([2,1])
            with col_submit:
                if st.button(f"⚡ FIRE ANSWER", key=f"submit_{q['id']}", use_container_width=True):
                    if chosen == q["answer"]:
                        st.session_state.quiz_scores[q["id"]] = "correct"
                        add_xp(100, f"Quiz {q['id']}")
                        st.success(f"✅ CORRECT HIT! +100 XP\n\n{q['explanation']}")
                        if q["id"] not in st.session_state.completed_quests:
                            st.session_state.completed_quests.append(q["id"])
                    else:
                        st.session_state.quiz_scores[q["id"]] = "wrong"
                        st.error(f"❌ MISS — Correct: {q['answer']}\n\n{q['explanation']}")
                    st.rerun()
            with col_clear:
                if st.button("🔄 RETRY", key=f"retry_{q['id']}", use_container_width=True):
                    if q["id"] in st.session_state.quiz_scores:
                        del st.session_state.quiz_scores[q["id"]]
                    st.rerun()


# ══════════════════════════════════════════════════════════════════
#  PAGE 5 — MISSION LOG
# ══════════════════════════════════════════════════════════════════
def page_mission_log():
    st.markdown("""
    <div class='tac-title' style='font-size:2rem;'>📊 MISSION LOG</div>
    <div class='tac-subtitle'>Your complete Python ascension record</div>
    """, unsafe_allow_html=True)

    xp    = st.session_state.xp
    level = st.session_state.level
    next_xp = [100,250,500,900,1400,2000,2700,3500,4500,6000,9999][min(level-1,10)]
    pct   = min(100, int((xp / next_xp) * 100))

    c1,c2,c3,c4 = st.columns(4)
    with c1: st.metric("⚡ TOTAL XP",    f"{xp:,}",      f"LVL {level}")
    with c2: st.metric("🎖️ RANK",        get_level_name(level), get_armor_name(st.session_state.armor_level))
    with c3: st.metric("✅ QUESTS DONE", len(st.session_state.completed_quests), f"/{12}")
    with c4: st.metric("💻 CODE RUNS",   st.session_state.total_code_runs, "executions")

    st.markdown("<div class='tac-section-header'>XP PROGRESSION</div>", unsafe_allow_html=True)

    # XP bar
    st.markdown(f"""
    <div style='background:#070d14; border:1px solid rgba(0,255,255,0.1);
                border-radius:8px; padding:1rem; margin-bottom:1rem;'>
        <div style='display:flex; justify-content:space-between;
                    font-family:"Share Tech Mono",monospace; font-size:0.72rem;
                    color:#4a6a8a; margin-bottom:0.4rem;'>
            <span>LVL {level}: {get_level_name(level)}</span>
            <span>{xp} / {next_xp} XP ({pct}%)</span>
            <span>LVL {level+1}: {get_level_name(level+1)}</span>
        </div>
        <div style='background:rgba(0,255,255,0.05); border:1px solid rgba(0,255,255,0.1);
                    border-radius:4px; height:16px; overflow:hidden;'>
            <div style='width:{pct}%; height:100%;
                        background:linear-gradient(90deg,#00ffff,#bf00ff);
                        box-shadow:0 0 15px rgba(0,255,255,0.4);
                        transition:width 1s ease;'></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Level progression chart
    st.markdown("<div class='tac-section-header'>LEVEL PROGRESSION MAP</div>", unsafe_allow_html=True)
    levels_data = {
        "LVL 1: Civilian":      100,
        "LVL 2: Recruit":       250,
        "LVL 3: Field Recruit": 500,
        "LVL 4: Operative":     900,
        "LVL 5: Ghost":         1400,
        "LVL 6: Specialist":    2000,
        "LVL 7: Veteran":       2700,
        "LVL 8: Elite":         3500,
        "LVL 9: Commander":     4500,
        "LVL 10: Grandmaster":  6000,
    }

    rows = []
    for name, xp_needed in levels_data.items():
        reached = st.session_state.xp >= xp_needed
        rows.append({
            "RANK": name,
            "XP REQUIRED": f"{xp_needed:,}",
            "STATUS": "✅ REACHED" if reached else f"🔒 {xp_needed - st.session_state.xp:,} XP needed"
        })

    st.dataframe(rows, use_container_width=True, hide_index=True)

    st.markdown("<div class='tac-section-header'>COMPLETED QUESTS</div>", unsafe_allow_html=True)

    if st.session_state.completed_quests:
        for quest in st.session_state.completed_quests:
            st.markdown(f"""
            <div style='background:#070d14; border:1px solid rgba(0,255,136,0.15);
                        border-left:3px solid #00ff88; border-radius:4px;
                        padding:0.5rem 1rem; margin:0.2rem 0;
                        font-family:"Share Tech Mono",monospace; font-size:0.8rem; color:#00ff88;'>
                ✅ {quest.upper().replace("_"," ")}
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class='intel-box'>
            No quests completed yet. Head to Arsenal or the Forge to begin.
        </div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
#  PAGE 6 — CONFIG
# ══════════════════════════════════════════════════════════════════
def page_config():
    st.markdown("""
    <div class='tac-title' style='font-size:2rem;'>⚙️ CONFIG</div>
    <div class='tac-subtitle'>Calibrate your Tactical OS</div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='tac-section-header'>OPERATIVE SETTINGS</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Operative Name", value=st.session_state.player_name)
        if name != st.session_state.player_name:
            st.session_state.player_name = name.upper()

        st.session_state.health = st.slider("Starting Health", 1, 100, st.session_state.health)
        st.session_state.ammo   = st.slider("Starting Ammo",   0,  50, st.session_state.ammo)

    with col2:
        st.markdown("""
        <div class='panel-card'>
            <div style='font-family:Orbitron,monospace; color:#00ffff; font-size:0.8rem;
                        letter-spacing:2px; margin-bottom:0.8rem;'>KEYBOARD SHORTCUTS</div>
            <div style='font-family:"Share Tech Mono",monospace; font-size:0.75rem;
                        color:#4a6a8a; line-height:2;'>
                Ctrl+R → Refresh dashboard<br>
                Ctrl+S → Save code in Forge<br>
                F5     → Re-run Streamlit<br>
                Ctrl+C → Stop server<br>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div class='tac-section-header'>DEPLOYMENT GUIDE</div>", unsafe_allow_html=True)

    st.code("""
# ═══════════════════════════════════════════
# TACTICAL OS — DEPLOYMENT COMMANDS
# ═══════════════════════════════════════════

# STEP 1: Install dependencies
pip install streamlit

# STEP 2: Run the app
streamlit run app.py

# STEP 3: Access in browser
# http://localhost:8501

# STEP 4: For production deployment
# Option A: Streamlit Community Cloud (free)
#   → Push to GitHub → deploy.streamlit.app
# Option B: Local network share
streamlit run app.py --server.address 0.0.0.0
    """, language="bash")

    st.markdown("<div class='tac-section-header'>SYSTEM RESET</div>", unsafe_allow_html=True)
    st.warning("⚠️ This will delete ALL your XP, quests, and progress. Irreversible.")
    confirm = st.checkbox("I understand — wipe all data")
    if confirm:
        if st.button("💀 HARD RESET — WIPE ALL DATA", type="primary", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.success("System wiped. Rebooting...")
            time.sleep(1)
            st.rerun()


# ══════════════════════════════════════════════════════════════════
#  MAIN ROUTER
# ══════════════════════════════════════════════════════════════════
def main():
    init_session_state()
    inject_global_css()
    render_sidebar()

    page = st.session_state.current_page

    if   page == "🏠 Command Center":  page_command_center()
    elif page == "⚔️ Arsenal (Learn)": page_arsenal()
    elif page == "🔨 Forge (Practice)":page_forge()
    elif page == "🎯 Battle Quiz":     page_battle_quiz()
    elif page == "📊 Mission Log":     page_mission_log()
    elif page == "⚙️ Config":          page_config()


if __name__ == "__main__":
    main()
