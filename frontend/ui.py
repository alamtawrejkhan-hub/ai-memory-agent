import streamlit as st
import sys
import os
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.brain import MajorProjectBrain

# 1. Professional Page Config
st.set_page_config(
    page_title="Alam AI | Enterprise Memory Agent", 
    page_icon="💠", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Modern UI Styling (Clean & Consistent)
st.markdown("""
    <style>
    .stApp { background-color: #0E1117; color: #E0E0E0; }
    [data-testid="stSidebar"] { background-color: #161B22; border-right: 1px solid #30363D; }
    .main-header { font-size: 2.5rem; font-weight: 700; color: #58A6FF; margin-bottom: 0.5rem; }
    .status-tag { padding: 4px 12px; border-radius: 15px; background: #238636; color: white; font-size: 0.8rem; }
    .stChatMessage { border: 1px solid #30363D !important; border-radius: 10px !important; margin-bottom: 10px; }
    </style>
    """, unsafe_allow_html=True)

# 3. Sidebar: The DevOps Dashboard
with st.sidebar:
    st.markdown("<h2 style='color: #58A6FF;'>💠 Control Center</h2>", unsafe_allow_html=True)
    st.divider()
    
    # System Health Section
    st.write("### 🔋 System Health")
    cols = st.columns(2)
    with cols[0]:
        st.caption("Status")
        st.markdown("<span class='status-tag'>ONLINE</span>", unsafe_allow_html=True)
    with cols[1]:
        st.caption("Memory")
        st.markdown("<span style='color: #79C0FF;'>Buffered</span>", unsafe_allow_html=True)
    
    st.divider()
    
    # Technical Metadata (Impresses Tech Leads)
    with st.expander("🛠️ Technical Specs", expanded=True):
        st.info("Architecture: Decoupled API-First")
        st.info("Optimization: 4GB RAM Low-Latency")
        st.info("Inference: Groq Cloud (Llama 3.3)")
    
    if st.button("🔄 Reset Session", use_container_width=True):
        st.session_state.messages = []
        st.session_state.brain.short_term_memory = []
        st.rerun()

# 4. Main Chat Interface
st.markdown("<h1 class='main-header'>AI Memory Agent</h1>", unsafe_allow_html=True)
st.markdown("---")

if "brain" not in st.session_state:
    st.session_state.brain = MajorProjectBrain()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Scrollable Chat Container
chat_container = st.container()

with chat_container:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# 5. Input Area (Fixed at bottom by Streamlit default)
if prompt := st.chat_input("Send a secure message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with chat_container.chat_message("user"):
        st.markdown(prompt)

    with chat_container.chat_message("assistant"):
        placeholder = st.empty()
        with st.spinner("Processing Context..."):
            start = time.time()
            response = st.session_state.brain.ask(prompt)
            duration = round(time.time() - start, 2)
            
            placeholder.markdown(response.content)
            st.caption(f"⚡ Latency: {duration}s | Context: Active")
            
    st.session_state.messages.append({"role": "assistant", "content": response.content})