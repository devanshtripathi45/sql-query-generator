import streamlit as st
from database import create_sample_db
from app import create_agent
import time

# --- Page Config ---
st.set_page_config(
    page_title="SQL Query Generator | AI Powered",
    page_icon="logo.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Premium Dark Theme CSS ---
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* Global Styles */
    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #0d1117 40%, #161b22 100%);
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main container */
    .block-container {
        padding-top: 2rem;
        max-width: 900px;
    }
    
    /* Hero Section */
    .hero-container {
        text-align: center;
        padding: 2.5rem 1rem 1.5rem;
        margin-bottom: 1rem;
    }
    
    .hero-badge {
        display: inline-block;
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.15), rgba(168, 85, 247, 0.15));
        border: 1px solid rgba(99, 102, 241, 0.3);
        color: #a78bfa;
        padding: 6px 18px;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 500;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 1.2rem;
    }
    
    .hero-title {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(135deg, #ffffff 0%, #a78bfa 50%, #6366f1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.8rem;
        line-height: 1.2;
    }
    
    .hero-subtitle {
        color: #8b949e;
        font-size: 1.15rem;
        font-weight: 300;
        max-width: 550px;
        margin: 0 auto;
        line-height: 1.6;
    }
    
    /* Glowing divider */
    .glow-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #6366f1, #a78bfa, #6366f1, transparent);
        border: none;
        margin: 1.5rem auto;
        max-width: 400px;
        border-radius: 2px;
    }
    
    /* Stats Row */
    .stats-row {
        display: flex;
        justify-content: center;
        gap: 2rem;
        margin: 1.5rem 0 2rem;
        flex-wrap: wrap;
    }
    
    .stat-item {
        text-align: center;
    }
    
    .stat-number {
        font-size: 1.5rem;
        font-weight: 700;
        color: #a78bfa;
    }
    
    .stat-label {
        font-size: 0.75rem;
        color: #8b949e;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 2px;
    }
    
    /* Glass Card */
    .glass-card {
        background: rgba(22, 27, 34, 0.8);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(99, 102, 241, 0.15);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1.2rem;
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        border-color: rgba(99, 102, 241, 0.4);
        box-shadow: 0 8px 32px rgba(99, 102, 241, 0.1);
        transform: translateY(-2px);
    }
    
    .card-header {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 1rem;
    }
    
    .card-icon {
        width: 36px;
        height: 36px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.1rem;
    }
    
    .card-icon-purple { background: linear-gradient(135deg, #6366f1, #8b5cf6); }
    .card-icon-blue { background: linear-gradient(135deg, #3b82f6, #06b6d4); }
    .card-icon-green { background: linear-gradient(135deg, #10b981, #34d399); }
    .card-icon-orange { background: linear-gradient(135deg, #f59e0b, #f97316); }
    
    .card-title {
        font-size: 1rem;
        font-weight: 600;
        color: #e6edf3;
    }
    
    /* Sample Question Chips */
    .chip-container {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
    }
    
    .chip {
        background: rgba(99, 102, 241, 0.1);
        border: 1px solid rgba(99, 102, 241, 0.25);
        color: #c4b5fd;
        padding: 8px 16px;
        border-radius: 50px;
        font-size: 0.85rem;
        cursor: pointer;
        transition: all 0.2s ease;
    }
    
    .chip:hover {
        background: rgba(99, 102, 241, 0.25);
        border-color: rgba(99, 102, 241, 0.5);
        transform: scale(1.03);
    }
    
    /* Database Schema Table */
    .schema-table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        margin-top: 0.5rem;
    }
    
    .schema-table th {
        background: rgba(99, 102, 241, 0.15);
        color: #a78bfa;
        padding: 10px 14px;
        text-align: left;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .schema-table th:first-child { border-radius: 8px 0 0 0; }
    .schema-table th:last-child { border-radius: 0 8px 0 0; }
    
    .schema-table td {
        padding: 10px 14px;
        color: #c9d1d9;
        font-size: 0.85rem;
        border-bottom: 1px solid rgba(99, 102, 241, 0.08);
    }
    
    .schema-table tr:hover td {
        background: rgba(99, 102, 241, 0.05);
    }
    
    .table-tag {
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.2), rgba(168, 85, 247, 0.2));
        color: #c4b5fd;
        padding: 3px 10px;
        border-radius: 6px;
        font-size: 0.78rem;
        font-weight: 500;
    }
    
    /* Result Box */
    .result-box {
        background: rgba(16, 185, 129, 0.08);
        border: 1px solid rgba(16, 185, 129, 0.3);
        border-radius: 12px;
        padding: 1.2rem;
        margin-top: 1rem;
    }
    
    .result-header {
        color: #34d399;
        font-weight: 600;
        font-size: 0.9rem;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    
    .result-content {
        color: #e6edf3;
        font-size: 1rem;
        line-height: 1.6;
    }
    
    /* Thinking animation */
    .thinking-box {
        background: rgba(99, 102, 241, 0.08);
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 12px;
        padding: 1.2rem;
        margin-top: 1rem;
        text-align: center;
    }
    
    .thinking-text {
        color: #a78bfa;
        font-size: 0.95rem;
        font-weight: 500;
    }
    
    /* Input Styling */
    .stTextInput > div > div > input {
        background: rgba(22, 27, 34, 0.9) !important;
        border: 1px solid rgba(99, 102, 241, 0.3) !important;
        border-radius: 12px !important;
        color: #e6edf3 !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 1rem !important;
        padding: 14px 18px !important;
        transition: all 0.3s ease !important;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #6366f1 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.15) !important;
    }
    
    .stTextInput > div > div > input::placeholder {
        color: #6b7280 !important;
    }
    
    .stTextInput label {
        color: #c9d1d9 !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background: rgba(13, 17, 23, 0.95) !important;
        border-right: 1px solid rgba(99, 102, 241, 0.15) !important;
    }
    
    section[data-testid="stSidebar"] .block-container {
        padding-top: 2rem;
    }
    
    /* Sidebar text */
    .sidebar-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #e6edf3;
        margin-bottom: 0.5rem;
    }
    
    .sidebar-text {
        color: #8b949e;
        font-size: 0.85rem;
        line-height: 1.6;
    }
    
    .tech-badge {
        display: inline-block;
        background: rgba(99, 102, 241, 0.12);
        border: 1px solid rgba(99, 102, 241, 0.2);
        color: #c4b5fd;
        padding: 4px 12px;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 500;
        margin: 3px;
    }
    
    /* History items */
    .history-item {
        background: rgba(22, 27, 34, 0.6);
        border: 1px solid rgba(99, 102, 241, 0.1);
        border-radius: 10px;
        padding: 10px 14px;
        margin-bottom: 8px;
        transition: all 0.2s ease;
    }
    
    .history-item:hover {
        border-color: rgba(99, 102, 241, 0.3);
    }
    
    .history-q {
        color: #c4b5fd;
        font-size: 0.82rem;
        font-weight: 500;
    }
    
    .history-a {
        color: #8b949e;
        font-size: 0.78rem;
        margin-top: 4px;
    }
    
    /* Footer */
    .app-footer {
        text-align: center;
        padding: 2rem 0 1rem;
        color: #484f58;
        font-size: 0.8rem;
    }
    
    .app-footer a {
        color: #6366f1;
        text-decoration: none;
    }
    
    /* Spinner override */
    .stSpinner > div {
        border-top-color: #6366f1 !important;
    }
    
    /* Button */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
        font-family: 'Inter', sans-serif !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        box-shadow: 0 4px 20px rgba(99, 102, 241, 0.4) !important;
        transform: translateY(-1px) !important;
    }
</style>
""", unsafe_allow_html=True)

# --- Initialize Database ---
create_sample_db()

# --- Session State ---
if "history" not in st.session_state:
    st.session_state.history = []
if "agent" not in st.session_state:
    st.session_state.agent = None

# --- Sidebar ---
with st.sidebar:
    st.markdown('<div class="sidebar-title">SQL Query Generator</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-text">AI-powered natural language to SQL converter. Ask questions in English and get instant database answers.</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Tech Stack
    st.markdown('<div class="sidebar-title">Tech Stack</div>', unsafe_allow_html=True)
    st.markdown("""
    <div>
        <span class="tech-badge">LangChain</span>
        <span class="tech-badge">Groq API</span>
        <span class="tech-badge">LLaMA 3</span>
        <span class="tech-badge">SQLAlchemy</span>
        <span class="tech-badge">SQLite</span>
        <span class="tech-badge">Streamlit</span>
        <span class="tech-badge">Python</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Database Info
    st.markdown('<div class="sidebar-title">Database Schema</div>', unsafe_allow_html=True)
    st.markdown("""
    <table class="schema-table">
        <tr><th>Table</th><th>Columns</th></tr>
        <tr><td><span class="table-tag">customers</span></td><td>id, name, city, email</td></tr>
        <tr><td><span class="table-tag">products</span></td><td>id, name, category, price</td></tr>
        <tr><td><span class="table-tag">orders</span></td><td>id, customer_id, product_id, quantity, total_amount, order_date</td></tr>
    </table>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # History
    st.markdown('<div class="sidebar-title">Query History</div>', unsafe_allow_html=True)
    if st.session_state.history:
        for item in reversed(st.session_state.history[-5:]):
            q_short = item["q"][:50] + "..." if len(item["q"]) > 50 else item["q"]
            a_short = item["a"][:60] + "..." if len(item["a"]) > 60 else item["a"]
            st.markdown(f"""
            <div class="history-item">
                <div class="history-q">Q: {q_short}</div>
                <div class="history-a">A: {a_short}</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown('<div class="sidebar-text">No queries yet. Ask your first question!</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    if st.button("Clear History"):
        st.session_state.history = []
        st.rerun()

# --- Main Content ---

# Hero Section
st.markdown("""
<div class="hero-container">
    <div class="hero-badge">AI Powered - LLaMA 3</div>
    <div class="hero-title">SQL Query Generator</div>
    <div class="hero-subtitle">
        Ask questions in plain English and let AI automatically generate SQL queries and fetch answers from your database.
    </div>
    <div class="glow-divider"></div>
</div>
""", unsafe_allow_html=True)

# Stats Row
st.markdown("""
<div class="stats-row">
    <div class="stat-item">
        <div class="stat-number">3</div>
        <div class="stat-label">Tables</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">18</div>
        <div class="stat-label">Records</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">LLaMA 3</div>
        <div class="stat-label">AI Model</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">&lt;2s</div>
        <div class="stat-label">Response</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Sample Questions
st.markdown("""
<div class="glass-card">
    <div class="card-header">
        <div class="card-icon card-icon-purple">?</div>
        <div class="card-title">Try These Sample Questions</div>
    </div>
    <div class="chip-container">
        <span class="chip">Which city has the most customers?</span>
        <span class="chip">Top 3 products by total sales</span>
        <span class="chip">Total revenue in February 2024</span>
        <span class="chip">Which customer spent the most?</span>
        <span class="chip">Show all orders from Mumbai</span>
        <span class="chip">Average order value by product</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Input Section
st.markdown("")
question = st.text_input(
    "Ask your question",
    placeholder="e.g., Which customer placed the most orders?",
    key="user_question"
)

col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    submit = st.button("Generate SQL & Get Answer", use_container_width=True)

# Process Question
if submit and question:
    st.markdown("""
    <div class="thinking-box">
        <div class="thinking-text">Analyzing question... Generating SQL... Fetching results...</div>
    </div>
    """, unsafe_allow_html=True)
    
    with st.spinner(""):
        try:
            if st.session_state.agent is None:
                st.session_state.agent = create_agent()
            
            result = st.session_state.agent.invoke(question)
            answer = result['output']
            
            # Save to history
            st.session_state.history.append({"q": question, "a": answer})
            
            # Show Result
            st.markdown(f"""
            <div class="result-box">
                <div class="result-header">Answer</div>
                <div class="result-content">{answer}</div>
            </div>
            """, unsafe_allow_html=True)
            
        except Exception as e:
            error_msg = str(e)
            st.markdown(f"""
            <div style="background: rgba(239, 68, 68, 0.08); border: 1px solid rgba(239, 68, 68, 0.3); 
                        border-radius: 12px; padding: 1.2rem; margin-top: 1rem;">
                <div style="color: #f87171; font-weight: 600; font-size: 0.9rem; margin-bottom: 0.5rem;">Error</div>
                <div style="color: #fca5a5; font-size: 0.9rem;">{error_msg}</div>
            </div>
            """, unsafe_allow_html=True)

# How It Works Section
st.markdown("")
st.markdown("""
<div class="glass-card">
    <div class="card-header">
        <div class="card-icon card-icon-blue">i</div>
        <div class="card-title">How It Works</div>
    </div>
    <table class="schema-table">
        <tr><th>Step</th><th>Process</th><th>Technology</th></tr>
        <tr><td style="color: #a78bfa; font-weight: 600;">1</td><td>You type a question in English</td><td><span class="table-tag">Streamlit</span></td></tr>
        <tr><td style="color: #a78bfa; font-weight: 600;">2</td><td>AI understands your intent</td><td><span class="table-tag">LLaMA 3</span></td></tr>
        <tr><td style="color: #a78bfa; font-weight: 600;">3</td><td>SQL query is generated automatically</td><td><span class="table-tag">LangChain</span></td></tr>
        <tr><td style="color: #a78bfa; font-weight: 600;">4</td><td>Query runs on the database</td><td><span class="table-tag">SQLAlchemy</span></td></tr>
        <tr><td style="color: #a78bfa; font-weight: 600;">5</td><td>You get the answer instantly</td><td><span class="table-tag">Groq API</span></td></tr>
    </table>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="app-footer">
    Built with LangChain + Groq + Streamlit | SQL Query Generator
</div>
""", unsafe_allow_html=True)
