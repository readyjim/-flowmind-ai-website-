import streamlit as st
import json

st.set_page_config(page_title="FlowMind AI", page_icon="🤖", layout="wide")

# Professional CSS - Fixed Mobile Spacing
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
.main { 
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #334155 100%);
    color: #f1f5f9;
    font-family: 'Inter', sans-serif;
}
h1 { color: #3b82f6 !important; font-size: 3rem !important; text-align: center; }
h2 { color: #60a5fa !important; font-size: 1.8rem !important; }
.card { 
    background: rgba(15,23,42,0.8); 
    border: 1px solid #3b82f6; 
    border-radius: 12px; 
    padding: 1.5rem; 
    margin: 1rem 0;
}
.workflow-badge {
    background: #3b82f6; 
    color: white; 
    padding: 0.3rem 0.8rem; 
    border-radius: 20px; 
    font-size: 0.8rem; 
    font-weight: 600;
}
@media (max-width: 768px) { h1 { font-size: 2rem !important; } }
</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div style='padding: 3rem 1rem; text-align: center;'>
    <h1>🚀 FlowMind AI</h1>
    <p style='font-size: 1.2rem; color: #94a3b8; max-width: 600px; margin: 0 auto 2rem;'>
        Build AI workflows instantly. No code required.
    </p>
</div>
""", unsafe_allow_html=True)

# WORKFLOW GALLERY - Your DeepSeek Workflow Added
st.markdown("""
<div style='padding: 2rem;'>
    <h2 style='text-align: center;'>📋 Ready-to-Use AI Workflows</h2>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

# DEEPSEEK TELEGRAM WORKFLOW
with col1:
    st.markdown("""
    <div class='card'>
        <div style='display: flex; align-items: center; margin-bottom: 1rem;'>
            <span class='workflow-badge'>🐋🤖 NEW</span>
            <h3 style='margin-left: 1rem; margin: 0;'>DeepSeek AI + Telegram</h3>
        </div>
        <p><strong>Features:</strong></p>
        <ul style='color: #94a3b8; padding-left: 1.5rem;'>
            <li>✅ Long-term memory 🧠</li>
            <li>✅ Voice/audio support 🎤</li>
            <li>✅ Image processing 🖼️</li>
            <li>✅ DeepSeek-R1 reasoning</li>
            <li>✅ Google Docs memory</li>
        </ul>
        """, unsafe_allow_html=True)
    if st.button("🚀 Deploy This Workflow", key="deepseek_deploy"):
        st.success("✅ DeepSeek Telegram workflow deployed!")
        st.balloons()

# Placeholder for other workflows
with col2:
    st.markdown("""
    <div class='card'>
        <h3>📧 Lead Follow-up</h3>
        <p>Auto-follow up leads who opened emails</p>
    </div>
    <div class='card'>
        <h3>💼 CRM Sync</h3>
        <p>Sync leads across all your CRM systems</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# Pricing Section
col_p1, col_p2, col_p3 = st.columns(3)
with col_p1:
    if st.button("$20 Starter Plan"):
        st.success("Starter activated!")
with col_p2:
    if st.button("$35 Pro Plan ⭐"):
        st.success("Pro activated!")
with col_p3:
    if st.button("$50 Business Plan"):
        st.success("Business activated!")

st.markdown("""
<div style='text-align: center; padding: 3rem; background: rgba(15,23,42,0.8); margin-top: 3rem;'>
    <h2>Ready to automate?</h2>
    <button onclick='window.open("https://github.com", "_blank")' 
            style='background: #3b82f6; color: white; padding: 1rem 2rem; 
                   border: none; border-radius: 8px; font-size: 1.1rem; cursor: pointer;'>
        🚀 Start Free Trial
    </button>
</div>
""", unsafe_allow_html=True)
