"""
E-Commerce FAQ Bot — REDESIGNED PREMIUM UI
Run: streamlit run capstone_streamlit.py
"""

import streamlit as st
import os
import uuid
import json
from datetime import datetime
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()

# ─────────────────────────────────────────────────────────────
# PAGE CONFIG  (must be first Streamlit call)
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ShopBot AI",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────────────────────
# GLOBAL CSS — Dark luxury theme with amber accents
# ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;1,9..40,300&display=swap');

/* ── Global reset ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0f !important;
    color: #e8e4dc !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stAppViewContainer"] > .main {
    background: #0a0a0f !important;
}

/* Hide default Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }
[data-testid="stToolbar"] { display: none; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0f0f18 !important;
    border-right: 1px solid #1e1e2e !important;
}
[data-testid="stSidebar"] > div:first-child {
    padding: 0 !important;
}

/* ── Sidebar scrollbar ── */
[data-testid="stSidebar"] ::-webkit-scrollbar { width: 3px; }
[data-testid="stSidebar"] ::-webkit-scrollbar-track { background: transparent; }
[data-testid="stSidebar"] ::-webkit-scrollbar-thumb { background: #2a2a3e; border-radius: 2px; }

/* ── Remove default widget backgrounds ── */
.stButton > button {
    background: transparent !important;
    border: 1px solid #2a2a3e !important;
    color: #a0a0b8 !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important;
    font-weight: 400 !important;
    padding: 8px 14px !important;
    transition: all 0.2s ease !important;
    text-align: left !important;
}
.stButton > button:hover {
    background: #1a1a28 !important;
    border-color: #f5a623 !important;
    color: #f5a623 !important;
    transform: translateX(3px) !important;
}

/* ── Chat input ── */
[data-testid="stChatInput"] {
    background: #0f0f18 !important;
    border-top: 1px solid #1e1e2e !important;
    padding: 16px 24px !important;
}
[data-testid="stChatInput"] textarea {
    background: #14141f !important;
    border: 1px solid #2a2a3e !important;
    border-radius: 12px !important;
    color: #e8e4dc !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
}
[data-testid="stChatInput"] textarea:focus {
    border-color: #f5a623 !important;
    box-shadow: 0 0 0 2px rgba(245,166,35,0.15) !important;
}
[data-testid="stChatInput"] button {
    background: #f5a623 !important;
    border-radius: 8px !important;
}

/* ── Chat messages ── */
[data-testid="stChatMessage"] {
    background: transparent !important;
    border: none !important;
    padding: 4px 0 !important;
}

/* ── Spinner ── */
[data-testid="stSpinner"] { color: #f5a623 !important; }

/* ── Info / success boxes ── */
.stAlert { 
    background: #14141f !important; 
    border: 1px solid #2a2a3e !important;
    border-radius: 10px !important;
    color: #a0a0b8 !important;
}

/* ── Scrollbar (main) ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: #0a0a0f; }
::-webkit-scrollbar-thumb { background: #2a2a3e; border-radius: 2px; }
::-webkit-scrollbar-thumb:hover { background: #f5a623; }

/* ── Custom component styles ── */
.shopbot-header {
    padding: 32px 32px 20px;
    border-bottom: 1px solid #1e1e2e;
}
.shopbot-logo {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 6px;
}
.shopbot-logo-icon {
    width: 40px;
    height: 40px;
    background: linear-gradient(135deg, #f5a623, #e8870a);
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    box-shadow: 0 4px 16px rgba(245,166,35,0.3);
}
.shopbot-logo-text {
    font-family: 'Syne', sans-serif;
    font-size: 20px;
    font-weight: 800;
    color: #f5f5f5;
    letter-spacing: -0.5px;
}
.shopbot-logo-text span { color: #f5a623; }
.shopbot-tagline {
    font-size: 12px;
    color: #5a5a78;
    font-weight: 300;
    letter-spacing: 0.5px;
}

.section-label {
    font-family: 'Syne', sans-serif;
    font-size: 10px;
    font-weight: 600;
    color: #3a3a58;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    padding: 24px 20px 8px;
}

.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(34, 197, 94, 0.1);
    border: 1px solid rgba(34, 197, 94, 0.2);
    border-radius: 20px;
    padding: 4px 12px;
    font-size: 11px;
    color: #22c55e;
    margin: 4px 20px 0;
}
.status-dot {
    width: 6px; height: 6px;
    background: #22c55e;
    border-radius: 50%;
    animation: pulse 2s infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.5; transform: scale(0.8); }
}

.history-item {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 10px 16px;
    margin: 2px 8px;
    border-radius: 8px;
    cursor: pointer;
    transition: all 0.15s ease;
    border: 1px solid transparent;
}
.history-item:hover {
    background: #14141f;
    border-color: #2a2a3e;
}
.history-item.active {
    background: #14141f;
    border-color: #f5a623;
}
.history-item-icon {
    width: 28px; height: 28px;
    background: #1a1a28;
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    flex-shrink: 0;
    margin-top: 1px;
}
.history-item-title {
    font-size: 12px;
    color: #c0c0d8;
    font-weight: 400;
    line-height: 1.4;
    overflow: hidden;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
}
.history-item-time {
    font-size: 10px;
    color: #3a3a58;
    margin-top: 2px;
}

.main-chat-area {
    max-width: 780px;
    margin: 0 auto;
    padding: 0 24px;
}

.welcome-screen {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 55vh;
    text-align: center;
    padding: 40px 20px;
}
.welcome-orb {
    width: 80px; height: 80px;
    background: linear-gradient(135deg, #f5a623, #e8870a);
    border-radius: 24px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 36px;
    margin-bottom: 24px;
    box-shadow: 0 8px 32px rgba(245,166,35,0.4);
    animation: float 3s ease-in-out infinite;
}
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-8px); }
}
.welcome-title {
    font-family: 'Syne', sans-serif;
    font-size: 32px;
    font-weight: 800;
    color: #f5f5f5;
    letter-spacing: -1px;
    margin-bottom: 10px;
    line-height: 1.2;
}
.welcome-title span { color: #f5a623; }
.welcome-sub {
    font-size: 15px;
    color: #5a5a78;
    font-weight: 300;
    margin-bottom: 36px;
    max-width: 400px;
    line-height: 1.6;
}
.quick-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    width: 100%;
    max-width: 480px;
}
.quick-card {
    background: #0f0f18;
    border: 1px solid #1e1e2e;
    border-radius: 12px;
    padding: 14px 16px;
    text-align: left;
    cursor: pointer;
    transition: all 0.2s ease;
}
.quick-card:hover {
    border-color: #f5a623;
    background: #14141f;
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(245,166,35,0.15);
}
.quick-card-icon { font-size: 20px; margin-bottom: 8px; }
.quick-card-text {
    font-size: 13px;
    color: #c0c0d8;
    font-weight: 400;
    line-height: 1.4;
}

.user-bubble {
    display: flex;
    justify-content: flex-end;
    margin: 12px 0;
    animation: slideInRight 0.3s ease;
}
@keyframes slideInRight {
    from { opacity: 0; transform: translateX(12px); }
    to   { opacity: 1; transform: translateX(0); }
}
.user-bubble-inner {
    background: linear-gradient(135deg, #f5a623, #e8870a);
    color: #0a0a0f;
    border-radius: 18px 18px 4px 18px;
    padding: 12px 18px;
    max-width: 72%;
    font-size: 14px;
    font-weight: 500;
    line-height: 1.5;
    box-shadow: 0 4px 16px rgba(245,166,35,0.25);
}

.bot-bubble {
    display: flex;
    gap: 12px;
    margin: 12px 0;
    align-items: flex-start;
    animation: slideInLeft 0.3s ease;
}
@keyframes slideInLeft {
    from { opacity: 0; transform: translateX(-12px); }
    to   { opacity: 1; transform: translateX(0); }
}
.bot-avatar {
    width: 32px; height: 32px;
    background: linear-gradient(135deg, #1a1a38, #2a2a50);
    border: 1px solid #2a2a4e;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    flex-shrink: 0;
    margin-top: 2px;
}
.bot-bubble-inner {
    background: #0f0f18;
    border: 1px solid #1e1e2e;
    border-radius: 4px 18px 18px 18px;
    padding: 14px 18px;
    max-width: 80%;
    font-size: 14px;
    color: #d8d4cc;
    line-height: 1.7;
}
.bot-meta {
    display: flex;
    gap: 8px;
    margin-top: 6px;
    align-items: center;
}
.bot-meta-tag {
    font-size: 10px;
    color: #3a3a58;
    background: #14141f;
    border: 1px solid #1e1e2e;
    border-radius: 4px;
    padding: 2px 8px;
}

.chat-header-bar {
    padding: 16px 32px;
    border-bottom: 1px solid #1e1e2e;
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: rgba(10,10,15,0.8);
    backdrop-filter: blur(10px);
    position: sticky;
    top: 0;
    z-index: 10;
}
.chat-title {
    font-family: 'Syne', sans-serif;
    font-size: 15px;
    font-weight: 700;
    color: #f5f5f5;
}
.chat-subtitle { font-size: 11px; color: #3a3a58; }
.msg-count-badge {
    background: rgba(245,166,35,0.15);
    border: 1px solid rgba(245,166,35,0.3);
    color: #f5a623;
    border-radius: 20px;
    padding: 3px 10px;
    font-size: 11px;
    font-weight: 500;
}

.typing-indicator {
    display: flex;
    gap: 4px;
    align-items: center;
    padding: 8px 0;
}
.typing-dot {
    width: 6px; height: 6px;
    background: #f5a623;
    border-radius: 50%;
    animation: typing 1.2s infinite;
}
.typing-dot:nth-child(2) { animation-delay: 0.2s; }
.typing-dot:nth-child(3) { animation-delay: 0.4s; }
@keyframes typing {
    0%, 100% { transform: translateY(0); opacity: 0.4; }
    50% { transform: translateY(-4px); opacity: 1; }
}

.new-chat-btn {
    background: linear-gradient(135deg, #f5a623, #e8870a) !important;
    border: none !important;
    color: #0a0a0f !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 12px !important;
    font-weight: 700 !important;
    letter-spacing: 0.5px !important;
    border-radius: 8px !important;
    padding: 10px 16px !important;
    width: calc(100% - 40px) !important;
    margin: 8px 20px !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    text-transform: uppercase !important;
}
.new-chat-btn:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(245,166,35,0.35) !important;
}

/* Override Streamlit's default message container */
[data-testid="stChatMessageContent"] {
    background: transparent !important;
    padding: 0 !important;
}
[data-testid="stChatMessageAvatarUser"],
[data-testid="stChatMessageAvatarAssistant"] {
    display: none !important;
}

div[data-testid="stVerticalBlock"] > div[data-testid="stVerticalBlock"] {
    gap: 0 !important;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# LOAD RESOURCES
# ─────────────────────────────────────────────────────────────
@st.cache_resource
def load_resources():
    from sentence_transformers import SentenceTransformer
    from langchain_groq import ChatGroq
    import chromadb
    from langgraph.graph import StateGraph, END
    from langgraph.checkpoint.memory import MemorySaver

    llm      = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
    embedder = SentenceTransformer("all-MiniLM-L6-v2")

    documents = [
        {'id': 'doc_001', 'topic': 'Shipping Policy', 'text': "We offer standard and express shipping. Standard shipping takes 3 to 7 business days. Orders above Rs.999 qualify for free shipping across India. Orders are processed within 24 hours of payment. Shipping charges depend on weight, speed, and destination. International shipping not available yet."},
        {'id': 'doc_002', 'topic': 'Return Policy',   'text': "Customers may request a return within 7 days of delivery. Items must be unused, undamaged, and in original packaging. Innerwear, perishables, and customised items are non-returnable. Return pickup scheduled within 48 hours of approval."},
        {'id': 'doc_003', 'topic': 'Refund Policy',   'text': "Refunds are initiated after quality inspection of returned product. Processing takes 5 to 7 business days. Refunds go to original payment method or store credit. Shipping charges are non-refundable unless seller error."},
        {'id': 'doc_004', 'topic': 'Payment Methods', 'text': "We accept credit card, debit card, net banking, UPI, and cash on delivery (COD). COD available for orders below Rs.5000. UPI payments processed instantly. Failed transactions refunded in 3 business days."},
        {'id': 'doc_005', 'topic': 'Order Tracking',  'text': "Track orders using the tracking ID sent via email or SMS. Tracking activates within 24 hours of dispatch. Order statuses: Processing, Shipped, Out for delivery, Delivered. Log into your account to view real-time updates."},
        {'id': 'doc_006', 'topic': 'Delivery Timeline','text': "Metro cities receive deliveries in 3 to 5 business days. Non-metro locations: 5 to 8 business days. Delays possible during peak seasons. Estimated delivery date shown at checkout."},
        {'id': 'doc_007', 'topic': 'Cancellation Policy','text': "Orders can be cancelled before shipment confirmation. Post-shipment cancellation is not possible. Cancel from your account dashboard. Refunds for cancellations processed in 5 business days."},
        {'id': 'doc_008', 'topic': 'Product Categories','text': "We sell electronics, fashion, home appliances, books, and accessories. Filter products by price, ratings, brand, and availability. Product availability depends on stock levels."},
        {'id': 'doc_009', 'topic': 'Warranty Policy', 'text': "Selected products carry manufacturer warranty of 6 months to 2 years. Claims must go through authorised service centres. Physical damage and misuse are not covered. Retain invoice for warranty verification."},
        {'id': 'doc_010', 'topic': 'Account & Support','text': "Create an account with email or mobile number. Dashboard lets you track orders, manage returns, and update profile. Contact support via chat or email. Support response within 24 hours. Password reset available on login page."},
    ]

    texts      = [d["text"]             for d in documents]
    ids        = [d["id"]               for d in documents]
    metadatas  = [{"topic": d["topic"]} for d in documents]
    embeddings = embedder.encode(texts).tolist()

    client     = chromadb.Client()
    collection = client.create_collection(name="faq_kb")
    collection.add(documents=texts, embeddings=embeddings, ids=ids, metadatas=metadatas)

    class State(TypedDict):
        question:  str
        retrieved: str
        answer:    str

    def retrieve(state):
        emb     = embedder.encode([state["question"]]).tolist()
        results = collection.query(query_embeddings=emb, n_results=2)
        return {"retrieved": " ".join(results["documents"][0])}

    def answer(state):
        prompt = (
            "You are ShopBot, a friendly and helpful e-commerce assistant. "
            "Answer ONLY from the context below. If the answer isn't there, say so politely.\n\n"
            f"Context:\n{state['retrieved']}\n\nQuestion: {state['question']}"
        )
        resp = llm.invoke(prompt)
        return {"answer": resp.content}

    graph = StateGraph(State)
    graph.add_node("retrieve", retrieve)
    graph.add_node("answer",   answer)
    graph.set_entry_point("retrieve")
    graph.add_edge("retrieve", "answer")
    graph.add_edge("answer",   END)

    return graph.compile(checkpointer=MemorySaver())

agent = load_resources()


# ─────────────────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────────────────
def _init_session():
    if "sessions"         not in st.session_state: st.session_state.sessions         = {}   # {id: {title, messages, ts}}
    if "active_session"   not in st.session_state: st.session_state.active_session   = None
    if "pending_question" not in st.session_state: st.session_state.pending_question = None

_init_session()

def new_session():
    sid = str(uuid.uuid4())
    st.session_state.sessions[sid] = {
        "title":    "New conversation",
        "messages": [],
        "ts":       datetime.now().strftime("%b %d, %H:%M")
    }
    st.session_state.active_session = sid
    st.session_state.pending_question = None
    return sid

def active_messages():
    sid = st.session_state.active_session
    if sid and sid in st.session_state.sessions:
        return st.session_state.sessions[sid]["messages"]
    return []

def run_agent(question: str) -> str:
    config = {"configurable": {"thread_id": st.session_state.active_session}}
    result = agent.invoke({"question": question}, config=config)
    return result.get("answer", "I'm sorry, I couldn't find an answer. Please contact support.")

def add_message(role: str, content: str):
    sid = st.session_state.active_session
    if sid:
        st.session_state.sessions[sid]["messages"].append({
            "role": role, "content": content,
            "time": datetime.now().strftime("%H:%M")
        })
        # Auto-title from first user message
        msgs = st.session_state.sessions[sid]["messages"]
        user_msgs = [m for m in msgs if m["role"] == "user"]
        if len(user_msgs) == 1:
            title = user_msgs[0]["content"][:38]
            if len(user_msgs[0]["content"]) > 38:
                title += "…"
            st.session_state.sessions[sid]["title"] = title

# Ensure at least one session exists
if st.session_state.active_session is None:
    new_session()


# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────
with st.sidebar:
    # Logo / branding
    st.markdown("""
    <div class="shopbot-header">
        <div class="shopbot-logo">
            <div class="shopbot-logo-icon">🛍️</div>
            <div class="shopbot-logo-text">Shop<span>Bot</span></div>
        </div>
        <div class="shopbot-tagline">AI-powered customer support</div>
    </div>
    """, unsafe_allow_html=True)

    # Status pill
    st.markdown("""
    <div class="status-pill">
        <div class="status-dot"></div>
        Online — Ready to help
    </div>
    """, unsafe_allow_html=True)

    # New chat button
    st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)
    if st.button("＋  New Conversation", use_container_width=True, key="new_chat_btn"):
        new_session()
        st.rerun()

    # Chat history
    st.markdown('<div class="section-label">Conversations</div>', unsafe_allow_html=True)

    sessions_sorted = sorted(
        st.session_state.sessions.items(),
        key=lambda x: x[1]["ts"],
        reverse=True
    )

    if not sessions_sorted:
        st.markdown('<p style="color:#3a3a58; font-size:12px; padding:0 20px;">No conversations yet.</p>', unsafe_allow_html=True)

    for sid, sdata in sessions_sorted:
        is_active   = sid == st.session_state.active_session
        msg_count   = len(sdata["messages"])
        active_cls  = "active" if is_active else ""
        icon        = "💬" if msg_count > 0 else "🆕"

        col1, col2 = st.columns([5, 1])
        with col1:
            if st.button(
                f"{sdata['title']}",
                key=f"sess_{sid}",
                use_container_width=True,
                help=f"{msg_count} messages • {sdata['ts']}"
            ):
                st.session_state.active_session = sid
                st.session_state.pending_question = None
                st.rerun()
        with col2:
            if st.button("🗑", key=f"del_{sid}", help="Delete"):
                del st.session_state.sessions[sid]
                if st.session_state.active_session == sid:
                    remaining = list(st.session_state.sessions.keys())
                    st.session_state.active_session = remaining[0] if remaining else None
                    if st.session_state.active_session is None:
                        new_session()
                st.rerun()

    # Quick-fire questions
    st.markdown('<div class="section-label">Quick Questions</div>', unsafe_allow_html=True)
    quick_qs = [
        ("📦", "Return policy?"),
        ("🚚", "Delivery time?"),
        ("💳", "Payment methods?"),
        ("🔍", "Track my order"),
        ("❌", "Cancel an order"),
        ("💰", "Refund process?"),
    ]
    for icon, q in quick_qs:
        if st.button(f"{icon}  {q}", key=f"quick_{q}", use_container_width=True):
            st.session_state.pending_question = q
            st.rerun()

    st.markdown('<div style="height:20px"></div>', unsafe_allow_html=True)
    st.markdown(f'<div style="padding:0 20px; font-size:10px; color:#2a2a3e;">ShopBot v1.0 • {len(st.session_state.sessions)} session(s)</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# MAIN AREA
# ─────────────────────────────────────────────────────────────
msgs = active_messages()
sid  = st.session_state.active_session
session_title = st.session_state.sessions[sid]["title"] if sid else "Chat"

# ── Top bar ──
msg_count = len(msgs)
st.markdown(f"""
<div class="chat-header-bar">
    <div>
        <div class="chat-title">{session_title}</div>
        <div class="chat-subtitle">ShopBot AI — E-Commerce Assistant</div>
    </div>
    <div class="msg-count-badge">{msg_count} message{"s" if msg_count != 1 else ""}</div>
</div>
""", unsafe_allow_html=True)

# ── Welcome screen (empty state) ──
if not msgs:
    st.markdown("""
    <div class="welcome-screen">
        <div class="welcome-orb">🛍️</div>
        <div class="welcome-title">Hi! I'm <span>ShopBot</span></div>
        <div class="welcome-sub">Your intelligent shopping assistant. Ask me anything about orders, shipping, returns, refunds, or payments.</div>
        <div class="quick-grid">
            <div class="quick-card">
                <div class="quick-card-icon">📦</div>
                <div class="quick-card-text">Return & refund policies</div>
            </div>
            <div class="quick-card">
                <div class="quick-card-icon">🚚</div>
                <div class="quick-card-text">Shipping & delivery times</div>
            </div>
            <div class="quick-card">
                <div class="quick-card-icon">💳</div>
                <div class="quick-card-text">Payment methods & COD</div>
            </div>
            <div class="quick-card">
                <div class="quick-card-icon">🔍</div>
                <div class="quick-card-text">Order tracking & status</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

else:
    # ── Chat messages ──
    st.markdown('<div style="padding: 12px 0 80px;">', unsafe_allow_html=True)
    for msg in msgs:
        if msg["role"] == "user":
            st.markdown(f"""
            <div class="user-bubble">
                <div class="user-bubble-inner">{msg['content']}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="bot-bubble">
                <div class="bot-avatar">🤖</div>
                <div>
                    <div class="bot-bubble-inner">{msg['content']}</div>
                    <div class="bot-meta">
                        <span class="bot-meta-tag">ShopBot</span>
                        <span class="bot-meta-tag">{msg.get('time','')}</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ── Handle pending quick-question ──
if st.session_state.pending_question:
    q = st.session_state.pending_question
    st.session_state.pending_question = None

    add_message("user", q)
    with st.spinner(""):
        ans = run_agent(q)
    add_message("assistant", ans)
    st.rerun()

# ── Chat input ──
if prompt := st.chat_input("Ask ShopBot anything about your order…"):
    add_message("user", prompt)
    with st.spinner(""):
        ans = run_agent(prompt)
    add_message("assistant", ans)
    st.rerun()