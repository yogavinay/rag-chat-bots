"""
app.py — Ad Astra School AI ✦ Premium Streamlit UI
=====================================================
A beautiful, dark-themed RAG chatbot for school information.
"""

import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)


# ╔══════════════════════════════════════════════════════════════════╗
# ║  1. PAGE CONFIG                                                 ║
# ╚══════════════════════════════════════════════════════════════════╝
st.set_page_config(
    page_title="Ad Astra School AI",
    page_icon="🏫",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ╔══════════════════════════════════════════════════════════════════╗
# ║  2. CUSTOM CSS — Dark Theme + Glassmorphism + Animations        ║
# ╚══════════════════════════════════════════════════════════════════╝
def apply_custom_css():
    """Inject all custom styles into the Streamlit app."""
    st.markdown("""
    <style>
    /* ── Google Fonts ─────────────────────────────────────── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

    /* ── Root Variables ───────────────────────────────────── */
    :root {
        --bg-primary:    #0a0f1a;
        --bg-secondary:  #0f1729;
        --bg-card:       #162032;
        --bg-glass:      rgba(15, 23, 41, 0.75);
        --border-color:  rgba(99, 102, 241, 0.15);
        --accent-indigo: #6366F1;
        --accent-violet: #8B5CF6;
        --accent-amber:  #F59E0B;
        --accent-emerald:#10B981;
        --accent-rose:   #F43F5E;
        --accent-sky:    #0EA5E9;
        --accent-teal:   #14B8A6;
        --text-primary:  #E2E8F0;
        --text-secondary:#94A3B8;
        --text-muted:    #64748B;
        --glow-indigo:   0 0 20px rgba(99, 102, 241, 0.3);
        --glow-violet:   0 0 20px rgba(139, 92, 246, 0.3);
    }

    /* ── Global Reset ─────────────────────────────────────── */
    .stApp {
        background: var(--bg-primary) !important;
        font-family: 'Inter', sans-serif !important;
        color: var(--text-primary) !important;
    }

    /* ── Sidebar ──────────────────────────────────────────── */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0c1024 0%, #0f1729 50%, #131b30 100%) !important;
        border-right: 1px solid var(--border-color) !important;
    }
    section[data-testid="stSidebar"] .stMarkdown p,
    section[data-testid="stSidebar"] .stMarkdown li,
    section[data-testid="stSidebar"] label {
        color: var(--text-secondary) !important;
        font-family: 'Inter', sans-serif !important;
    }
    section[data-testid="stSidebar"] .stSelectbox label,
    section[data-testid="stSidebar"] .stRadio label {
        color: var(--text-secondary) !important;
        font-weight: 500 !important;
        font-size: 0.85rem !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    /* ── Headings ─────────────────────────────────────────── */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Inter', sans-serif !important;
        color: var(--text-primary) !important;
    }

    /* ── Chat Messages ────────────────────────────────────── */
    .stChatMessage {
        background: var(--bg-card) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 16px !important;
        padding: 1.2rem !important;
        margin-bottom: 1rem !important;
        backdrop-filter: blur(12px) !important;
        animation: fadeSlideIn 0.4s ease-out !important;
    }
    @keyframes fadeSlideIn {
        from { opacity: 0; transform: translateY(12px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    .stChatMessage p, .stChatMessage li, .stChatMessage span {
        color: var(--text-primary) !important;
        font-family: 'Inter', sans-serif !important;
        line-height: 1.7 !important;
    }
    .stChatMessage strong {
        color: var(--accent-amber) !important;
    }

    /* ── Code Blocks ──────────────────────────────────────── */
    .stChatMessage pre, .stChatMessage code,
    pre, code, .stCode {
        font-family: 'JetBrains Mono', 'Fira Code', monospace !important;
    }
    .stChatMessage pre {
        background: #0d1117 !important;
        border: 1px solid rgba(99, 102, 241, 0.2) !important;
        border-radius: 12px !important;
        padding: 1rem !important;
    }

    /* ── Chat Input ───────────────────────────────────────── */
    .stChatInput {
        border-color: var(--border-color) !important;
    }
    .stChatInput > div {
        background: var(--bg-card) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 14px !important;
    }
    .stChatInput textarea {
        color: var(--text-primary) !important;
        font-family: 'Inter', sans-serif !important;
        caret-color: var(--accent-indigo) !important;
    }

    /* ── Custom Buttons (Quick Prompts) ───────────────────── */
    div.stButton > button {
        background: linear-gradient(135deg, rgba(99,102,241,0.1), rgba(139,92,246,0.1)) !important;
        border: 1px solid rgba(99, 102, 241, 0.3) !important;
        border-radius: 10px !important;
        color: var(--accent-violet) !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.82rem !important;
        font-weight: 500 !important;
        padding: 0.45rem 1rem !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        cursor: pointer !important;
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, rgba(99,102,241,0.25), rgba(139,92,246,0.25)) !important;
        border-color: var(--accent-indigo) !important;
        box-shadow: var(--glow-indigo) !important;
        transform: translateY(-1px) !important;
    }

    /* ── Expander (Source Docs) ────────────────────────────── */
    .streamlit-expanderHeader {
        background: var(--bg-card) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 10px !important;
        color: var(--text-secondary) !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.82rem !important;
    }
    .streamlit-expanderContent {
        background: var(--bg-secondary) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 0 0 10px 10px !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.78rem !important;
        color: var(--text-muted) !important;
    }

    /* ── Selectbox & Radio ────────────────────────────────── */
    .stSelectbox > div > div,
    .stMultiSelect > div > div {
        background: var(--bg-card) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 10px !important;
        color: var(--text-primary) !important;
    }

    /* ── Divider ──────────────────────────────────────────── */
    hr {
        border-color: var(--border-color) !important;
    }

    /* ── Scrollbar ─────────────────────────────────────────── */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: var(--bg-primary); }
    ::-webkit-scrollbar-thumb { background: var(--border-color); border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: var(--accent-indigo); }

    /* ── Stat Cards ───────────────────────────────────────── */
    .stat-card {
        background: linear-gradient(135deg, var(--bg-card), var(--bg-glass));
        border: 1px solid var(--border-color);
        border-radius: 14px;
        padding: 1rem 1.2rem;
        text-align: center;
        transition: all 0.3s ease;
    }
    .stat-card:hover {
        border-color: var(--accent-indigo);
        box-shadow: var(--glow-indigo);
        transform: translateY(-2px);
    }
    .stat-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, var(--accent-indigo), var(--accent-violet));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .stat-label {
        font-family: 'Inter', sans-serif;
        font-size: 0.75rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 4px;
    }

    /* ── Info Badge ───────────────────────────────────────── */
    .info-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 4px 12px;
        border-radius: 20px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        font-weight: 600;
        margin: 2px 4px;
    }
    .badge-students {
        background: rgba(99, 102, 241, 0.15);
        color: #818CF8;
        border: 1px solid rgba(99, 102, 241, 0.3);
    }
    .badge-attendance {
        background: rgba(16, 185, 129, 0.15);
        color: #34D399;
        border: 1px solid rgba(16, 185, 129, 0.3);
    }
    .badge-marks {
        background: rgba(245, 158, 11, 0.15);
        color: #FBBF24;
        border: 1px solid rgba(245, 158, 11, 0.3);
    }
    .badge-class {
        background: rgba(14, 165, 233, 0.15);
        color: #38BDF8;
        border: 1px solid rgba(14, 165, 233, 0.3);
    }

    /* ── Logo / App Title ─────────────────────────────────── */
    .app-logo {
        text-align: center;
        padding: 1.5rem 0 1rem 0;
    }
    .app-logo .logo-icon {
        font-size: 3rem;
        display: block;
        margin-bottom: 0.3rem;
        animation: float 3s ease-in-out infinite;
    }
    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50%      { transform: translateY(-6px); }
    }
    .app-logo .logo-title {
        font-family: 'Inter', sans-serif;
        font-weight: 700;
        font-size: 1.4rem;
        background: linear-gradient(135deg, #6366F1, #8B5CF6, #A78BFA);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .app-logo .logo-sub {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        color: var(--text-muted);
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    /* ── Quick Info Card ──────────────────────────────────── */
    .info-card {
        background: linear-gradient(135deg, rgba(99,102,241,0.08), rgba(139,92,246,0.06));
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 14px;
        padding: 1rem 1.1rem;
        margin-top: 0.5rem;
    }
    .info-card .info-label {
        font-family: 'Inter', sans-serif;
        font-size: 0.7rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        color: var(--accent-indigo);
        margin-bottom: 0.5rem;
    }
    .info-card .info-title {
        font-family: 'Inter', sans-serif;
        font-size: 0.92rem;
        font-weight: 600;
        color: var(--text-primary);
        margin-bottom: 0.3rem;
    }
    .info-card .info-detail {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        color: var(--text-muted);
        line-height: 1.6;
    }

    /* ── Welcome Hero ─────────────────────────────────────── */
    .welcome-hero {
        text-align: center;
        padding: 3rem 2rem 2rem 2rem;
        animation: fadeSlideIn 0.6s ease-out;
    }
    .welcome-hero .hero-icon {
        font-size: 4rem;
        margin-bottom: 1rem;
        display: block;
    }
    .welcome-hero .hero-title {
        font-family: 'Inter', sans-serif;
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #6366F1, #8B5CF6, #A78BFA);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
    }
    .welcome-hero .hero-sub {
        font-family: 'Inter', sans-serif;
        font-size: 1rem;
        color: var(--text-muted);
        max-width: 550px;
        margin: 0 auto;
        line-height: 1.6;
    }

    /* ── Feature Cards Grid ──────────────────────────────── */
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1rem;
        margin: 2rem auto;
        max-width: 700px;
    }
    .feature-card {
        background: var(--bg-card);
        border: 1px solid var(--border-color);
        border-radius: 14px;
        padding: 1.2rem 1rem;
        text-align: center;
        transition: all 0.3s ease;
    }
    .feature-card:hover {
        border-color: var(--accent-indigo);
        transform: translateY(-3px);
        box-shadow: var(--glow-indigo);
    }
    .feature-card .fc-icon {
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
    }
    .feature-card .fc-title {
        font-family: 'Inter', sans-serif;
        font-size: 0.85rem;
        font-weight: 600;
        color: var(--text-primary);
        margin-bottom: 0.3rem;
    }
    .feature-card .fc-desc {
        font-size: 0.72rem;
        color: var(--text-muted);
    }

    /* ── Source chip ───────────────────────────────────────── */
    .source-chip {
        display: inline-block;
        padding: 2px 10px;
        border-radius: 12px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        font-weight: 500;
        background: rgba(99, 102, 241, 0.1);
        color: #818CF8;
        border: 1px solid rgba(99, 102, 241, 0.25);
        margin-right: 6px;
    }

    /* ── Hide Streamlit branding ──────────────────────────── */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }

    /* ── Remove white borders / backgrounds ────────────────── */
    header[data-testid="stHeader"],
    div[data-testid="stBottom"],
    .stBottom,
    [data-testid="stBottomBlockContainer"] {
        background: transparent !important;
        background-color: transparent !important;
        border: none !important;
    }
    header[data-testid="stHeader"]::before,
    header[data-testid="stHeader"]::after,
    div[data-testid="stBottom"]::before,
    div[data-testid="stBottom"]::after,
    .stBottom::before,
    .stBottom::after {
        background: none !important;
        background-image: none !important;
        display: none !important;
    }
    .stMainBlockContainer, .block-container,
    [data-testid="stAppViewBlockContainer"] {
        background: transparent !important;
    }
    div[data-testid="stDecoration"] {
        display: none !important;
    }

    /* ── File uploader style ──────────────────────────────── */
    .stFileUploader {
        background: transparent !important;
    }
    .stFileUploader > div {
        background: var(--bg-card) !important;
        border: 1px dashed var(--border-color) !important;
        border-radius: 12px !important;
    }

    /* ── Spinner ──────────────────────────────────────────── */
    .stSpinner > div {
        border-top-color: var(--accent-indigo) !important;
    }
    </style>
    """, unsafe_allow_html=True)


# ╔══════════════════════════════════════════════════════════════════╗
# ║  3. SESSION STATE MANAGEMENT                                    ║
# ╚══════════════════════════════════════════════════════════════════╝
def init_session_state():
    """Initialise all session-state keys used across the app."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "rag_ready" not in st.session_state:
        st.session_state.rag_ready = False


# ╔══════════════════════════════════════════════════════════════════╗
# ║  4. SCHOOL DATA CONSTANTS                                      ║
# ╚══════════════════════════════════════════════════════════════════╝
EXAM_SCHEDULE = [
    {"exam": "Unit Test 1", "date": "July 15"},
    {"exam": "Mid-Term Exams", "date": "Sep 10–15"},
    {"exam": "Unit Test 2", "date": "December 5"},
    {"exam": "Final Exams", "date": "Mar 1–10"},
]


# ╔══════════════════════════════════════════════════════════════════╗
# ║  5. RAG PIPELINE CALL                                          ║
# ╚══════════════════════════════════════════════════════════════════╝
def call_rag_pipeline(query: str, category_filter: str, api_key: str = None):
    """
    Call the RAG backend and return the response dict.
    """
    from rag_chain import get_rag_response
    return get_rag_response(query, category_filter, api_key)


# ╔══════════════════════════════════════════════════════════════════╗
# ║  6. SIDEBAR RENDERING                                          ║
# ╚══════════════════════════════════════════════════════════════════╝
def render_sidebar():
    """Render the full sidebar: logo, filters, upload, and school info."""
    with st.sidebar:

        # ── App Logo ─────────────────────────────────────────
        st.markdown("""
        <div class="app-logo">
            <span class="logo-icon">🏫</span>
            <div class="logo-title">Ad Astra School AI</div>
            <div class="logo-sub">Smart School Assistant</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # ── Category Filter ─────────────────────────────────
        st.markdown("##### 🏷️ Query Category")
        category = st.selectbox(
            "Category",
            [
                "All Categories",
                "Student Records",
                "Marks & Grades",
                "Attendance",
                "Fee Structure",
                "Exam Schedule",
                "Timetable",
                "School Rules",
            ],
            label_visibility="collapsed",
        )

        st.markdown("---")

        # ── API Key Input ───────────────────────────────────
        st.markdown("##### 🔑 API Key (Optional)")
        user_api_key = st.text_input(
            "Gemini API Key",
            type="password",
            placeholder="Paste your API key here...",
            help="If not provided, the app will try to use the key from your .env file.",
            label_visibility="collapsed"
        )

        st.markdown("---")

        # ── Clear Chat ───────────────────────────────────────
        if st.button("🗑️  Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

        st.markdown("---")

        # ── Upload Documents ─────────────────────────────────
        st.markdown("##### 📄 Upload Documents")
        uploaded_file = st.file_uploader(
            "Upload PDF or TXT for ingestion",
            type=["pdf", "txt", "json"],
            label_visibility="collapsed",
        )
        if uploaded_file:
            st.success(f"📎 **{uploaded_file.name}** uploaded!")
            save_path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)), "data", uploaded_file.name
            )
            with open(save_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            st.caption("Run `python ingest.py` to index this file.")

        st.markdown("---")

        # ── Exam Schedule Card ───────────────────────────────
        st.markdown("""
        <div class="info-card">
            <div class="info-label">📅 Upcoming Exams</div>
        </div>
        """, unsafe_allow_html=True)

        for exam in EXAM_SCHEDULE:
            st.markdown(f"""
            <div style="display:flex; justify-content:space-between; padding:4px 12px; font-size:0.8rem;">
                <span style="color: var(--text-secondary); font-family: 'Inter', sans-serif;">{exam['exam']}</span>
                <span style="color: var(--accent-amber); font-family: 'JetBrains Mono', monospace; font-size: 0.75rem;">{exam['date']}</span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # ── School Quick Facts ───────────────────────────────
        st.markdown("""
        <div class="info-card">
            <div class="info-label">🏫 Quick Facts</div>
            <div class="info-detail">
                📍 Annual Fee: ₹60,000<br>
                📝 Exam Fee: ₹2,000/term<br>
                🚌 Transport: ₹15,000/yr<br>
                ⚠️ Min Attendance: 75%
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("")
        st.caption("Built with ❤️ using LangChain + Gemini + ChromaDB")

    return category, user_api_key


# ╔══════════════════════════════════════════════════════════════════╗
# ║  7. QUICK PROMPT SUGGESTIONS                                   ║
# ╚══════════════════════════════════════════════════════════════════╝
def render_quick_prompts():
    """Render quick prompt suggestion buttons above the chat input."""
    suggestions = [
        "📊 Show all students",
        "📈 Highest marks",
        "📅 Exam schedule",
        "💰 Fee structure",
        "📋 School rules",
        "🕐 Class 10 timetable",
    ]

    cols = st.columns(len(suggestions))
    for i, suggestion in enumerate(suggestions):
        with cols[i]:
            if st.button(suggestion, key=f"quick_{i}", use_container_width=True):
                # Remove emoji prefix for the query
                clean_query = suggestion.split(" ", 1)[1] if " " in suggestion else suggestion
                st.session_state.messages.append(
                    {"role": "user", "content": clean_query}
                )
                st.rerun()


# ╔══════════════════════════════════════════════════════════════════╗
# ║  8. CHAT INTERFACE RENDERING                                   ║
# ╚══════════════════════════════════════════════════════════════════╝
def render_chat_history():
    """Display all past chat messages with avatars and sources."""
    for i, msg in enumerate(st.session_state.messages):
        avatar = "👤" if msg["role"] == "user" else "🏫"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])

            # Show source documents in an expander
            if msg["role"] == "assistant":
                if "sources" in msg and msg["sources"]:
                    with st.expander(f"📚 Source Documents ({len(msg['sources'])} retrieved)", expanded=False):
                        for j, src in enumerate(msg["sources"]):
                            st.markdown(
                                f'<span class="source-chip">{src["source"]}</span>',
                                unsafe_allow_html=True,
                            )
                            st.caption(src["content"])
                            if j < len(msg["sources"]) - 1:
                                st.markdown("---")


def render_welcome():
    """Show the welcome hero when chat is empty."""
    st.markdown("""
    <div class="welcome-hero">
        <span class="hero-icon">🏫</span>
        <div class="hero-title">Welcome to Ad Astra School AI</div>
        <div class="hero-sub">
            Your intelligent school assistant — ask about student records,
            marks, attendance, fees, exam schedules, timetables, and more!
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Feature cards
    st.markdown("""
    <div class="feature-grid">
        <div class="feature-card">
            <div class="fc-icon">👨‍🎓</div>
            <div class="fc-title">Student Records</div>
            <div class="fc-desc">Search & view student info</div>
        </div>
        <div class="feature-card">
            <div class="fc-icon">📊</div>
            <div class="fc-title">Marks & Grades</div>
            <div class="fc-desc">Analyze academic performance</div>
        </div>
        <div class="feature-card">
            <div class="fc-icon">📅</div>
            <div class="fc-title">Exam Schedule</div>
            <div class="fc-desc">View upcoming exams & dates</div>
        </div>
        <div class="feature-card">
            <div class="fc-icon">✅</div>
            <div class="fc-title">Attendance</div>
            <div class="fc-desc">Check attendance records</div>
        </div>
        <div class="feature-card">
            <div class="fc-icon">💰</div>
            <div class="fc-title">Fee Details</div>
            <div class="fc-desc">Fee structure & payments</div>
        </div>
        <div class="feature-card">
            <div class="fc-icon">📋</div>
            <div class="fc-title">School Rules</div>
            <div class="fc-desc">Policies & guidelines</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ╔══════════════════════════════════════════════════════════════════╗
# ║  9. MAIN APPLICATION                                           ║
# ╚══════════════════════════════════════════════════════════════════╝
def main():
    """Entry point — wire everything together."""

    # Apply custom CSS
    apply_custom_css()

    # Initialise session state
    init_session_state()

    # Render sidebar and get filter selections
    category_filter, user_api_key = render_sidebar()

    # ── Main Chat Area ───────────────────────────────────────
    if not st.session_state.messages:
        render_welcome()

    # Quick prompt suggestions
    render_quick_prompts()

    # Display chat history
    render_chat_history()

    # ── Chat Input ───────────────────────────────────────────
    if prompt := st.chat_input("Ask about students, marks, attendance, fees, schedules..."):
        # Show user message immediately
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)

        # Generate assistant response
        with st.chat_message("assistant", avatar="🏫"):
            with st.spinner("🔍 Searching school database..."):
                try:
                    result = call_rag_pipeline(prompt, category_filter, user_api_key)
                    answer = result["answer"]
                    sources = result.get("sources", [])
                except Exception as e:
                    answer = (
                        f"⚠️ Sorry, an error occurred: `{e}`\n\n"
                        "Please make sure you've run `python ingest.py` and your "
                        "`.env` file contains a valid `GEMINI_API_KEY`."
                    )
                    sources = []

            # Render the answer
            st.markdown(answer)

            # Source documents expander
            if sources:
                with st.expander(f"📚 Source Documents ({len(sources)} retrieved)", expanded=False):
                    for j, src in enumerate(sources):
                        st.markdown(
                            f'<span class="source-chip">{src["source"]}</span>',
                            unsafe_allow_html=True,
                        )
                        st.caption(src["content"])
                        if j < len(sources) - 1:
                            st.markdown("---")

        # Save to history with sources
        st.session_state.messages.append(
            {"role": "assistant", "content": answer, "sources": sources}
        )


# ── Run ──────────────────────────────────────────────────────
if __name__ == "__main__":
    main()
