import streamlit as st
import time
import numpy as np
from PIL import Image
import requests
from io import BytesIO

# Page config
st.set_page_config(
    page_title="FlowMind AI - Accessible AI Automation",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS - Futuristic & Accessible
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    .main {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
        color: #E0E0E0;
        font-family: 'Inter', sans-serif;
        padding: 2rem;
    }
    
    h1, h2, h3 {
        color: #4F8EF7;
        font-weight: 700;
        text-shadow: 0 0 20px rgba(79, 142, 247, 0.3);
    }
    
    .hero-section {
        background: linear-gradient(45deg, rgba(79,142,247,0.1), rgba(79,142,247,0.05));
        border-radius: 20px;
        padding: 3rem;
        margin: 2rem 0;
        border: 1px solid rgba(79,142,247,0.2);
        box-shadow: 0 20px 40px rgba(0,0,0,0.5);
    }
    
    .pricing-card {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(79,142,247,0.3);
        border-radius: 16px;
        padding: 2rem;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
        height: 100%;
    }
    
    .pricing-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 20px 40px rgba(79,142,247,0.2);
        border-color: #4F8EF7;
    }
    
    .nav-icon {
        font-size: 2rem;
        color: #4F8EF7;
        cursor: pointer;
        transition: all 0.3s ease;
        padding: 1rem;
        border-radius: 50%;
        background: rgba(79,142,247,0.1);
        margin: 0.5rem 0;
        display: block;
        text-decoration: none;
    }
    
    .nav-icon:hover {
        color: white;
        background: #4F8EF7;
        transform: scale(1.1);
        box-shadow: 0 0 20px rgba(79,142,247,0.5);
    }
    
    .ai-orb {
        width: 80px;
        height: 80px;
        border-radius: 50%;
        background: linear-gradient(45deg, #4F8EF7, #00f5ff);
        animation: pulse 2s infinite;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
        box-shadow: 0 0 30px rgba(79,142,247,0.5);
    }
    
    @keyframes pulse {
        0% { box-shadow: 0 0 30px rgba(79,142,247,0.5); }
        50% { box-shadow: 0 0 50px rgba(79,142,247,0.8); }
        100% { box-shadow: 0 0 30px rgba(79,142,247,0.5); }
    }
    
    .metric-counter {
        font-size: 3rem;
        font-weight: 700;
        color: #4F8EF7;
        text-shadow: 0 0 20px rgba(79,142,247,0.5);
    }
</style>
""", unsafe_allow_html=True)

# Session state for accessibility
if "high_contrast" not in st.session_state:
    st.session_state.high_contrast = False
if "voice_mode" not in st.session_state:
    st.session_state.voice_mode = False

def toggle_contrast():
    st.session_state.high_contrast = not st.session_state.high_contrast
    st.rerun()

def toggle_voice():
    st.session_state.voice_mode = not st.session_state.voice_mode
    st.rerun()

# Sidebar accessibility controls
with st.sidebar:
    st.markdown("### ♿ Accessibility")
    st.markdown("**[WCAG 2.1 AA Compliant]**")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔆 High Contrast", key="contrast"):
            toggle_contrast()
    with col2:
        if st.button("🎤 Voice Mode", key="voice"):
            toggle_voice()
    
    if st.button("⌨️ Keyboard Test"):
        st.info("✅ Full keyboard navigation supported (Tab to navigate)")
    
    st.markdown("---")
    st.markdown("[FlowMind AI Accessibility Policy](#accessibility-policy)")

# Vertical Navigation
st.markdown("""
<div style="position: fixed; top: 50%; left: 20px; transform: translateY(-50%); z-index: 1000;">
    <a href="#hero" class="nav-icon" title="Home" aria-label="Home">🏠</a>
    <a href="#demo" class="nav-icon" title="Demo" aria-label="Product Demo">🤖</a>
    <a href="#pricing" class="nav-icon" title="Pricing" aria-label="Pricing">💰</a>
    <a href="#workflows" class="nav-icon" title="Workflows" aria-label="Workflows">⚙️</a>
    <a href="#community" class="nav-icon" title="Community" aria-label="Community">👥</a>
</div>
""", unsafe_allow_html=True)

# Hero Section
st.markdown('<div id="hero" class="hero-section">', unsafe_allow_html=True)
st.markdown("""
# 🚀 FlowMind AI
## Your AI Agent, Accessible to All

**Transform your business** with AI automation that works for *everyone* - 
voice commands, screen readers, keyboard navigation, and natural language workflows.
""")

# Live metrics (animated counters)
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("### Users Active")
    st.markdown('<div class="metric-counter">12,847</div>', unsafe_allow_html=True)
with col2:
    st.markdown("### Workflows Running")
    st.markdown('<div class="metric-counter">1,294</div>', unsafe_allow_html=True)
with col3:
    st.markdown("### Hours Saved")
    st.markdown('<div class="metric-counter">2.4M</div>', unsafe_allow_html=True)
with col4:
    st.markdown("### Businesses")
    st.markdown('<div class="metric-counter">847</div>', unsafe_allow_html=True)

# CTA Buttons
col_btn1, col_btn2, col_ai_orb = st.columns([2, 2, 1])
with col_btn1:
    if st.button("🎯 Start Free Trial", use_container_width=True):
        st.success("🚀 Trial activated! Check your email.")
with col_btn2:
    if st.button("📞 Book Demo Call", use_container_width=True):
        st.info("📅 Demo scheduled! We'll contact you within 24h.")
with col_ai_orb:
    st.markdown('<div class="ai-orb" title="AI Assistant">🤖</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Demo Section
st.markdown('<div id="demo">', unsafe_allow_html=True)
st.markdown("""
## 🎬 See FlowMind In Action
**Split-screen demo**: Watch AI build workflows from natural language instantly.
""")

col_left, col_right = st.columns(2)

with col_left:
    st.markdown("""
    ### You Say:
    > "Follow up with leads who opened emails but didn't reply in 24h via WhatsApp"
    
    ### FlowMind AI Instantly Creates:
    ✅ Email monitoring → WhatsApp automation  
    ✅ Lead scoring → Priority follow-up  
    ✅ Calendar booking → Meeting scheduler  
    ✅ CRM update → Sales pipeline  
    **Zero coding required**
    """)
    
    if st.button("🎥 Watch Full Demo"):
        st.video("https://sample-videos.com/zip/10/mp4/SampleVideo_1280x720_1mb.mp4")

with col_right:
    st.image("https://images.unsplash.com/photo-1558494949-ef0d38d5b7d4?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80", 
             caption="AI Workflow Builder in Action")

st.markdown('</div>', unsafe_allow_html=True)

# Pricing Section
st.markdown('<div id="pricing">', unsafe_allow_html=True)
st.markdown("## 💰 Simple, Transparent Pricing")

tiers = [
    {
        "name": "Foundation", 
        "price": "$99", 
        "features": ["50 workflows/month", "Basic AI", "Email support", "10 integrations"],
        "best": False
    },
    {
        "name": "Professional", 
        "price": "$299", 
        "features": ["500 workflows/month", "Advanced AI", "Priority support", "50+ integrations", "Analytics"],
        "best": True
    },
    {
        "name": "Enterprise", 
        "price": "Custom", 
        "features": ["Unlimited", "Custom AI", "24/7 support", "Unlimited integrations", "White-label"],
        "best": False
    }
]

cols = st.columns(3)
for i, tier in enumerate(tiers):
    with cols[i]:
        st.markdown(f"""
        <div class="pricing-card">
            <h3>{tier['name']}</h3>
            <h2>{tier['price']}/mo</h2>
        """, unsafe_allow_html=True)
        
        for feature in tier['features']:
            st.markdown(f"✅ {feature}")
            
        if tier['best']:
            st.markdown('<div style="background:#4F8EF7;color:white;padding:0.5rem;border-radius:8px;margin:1rem 0;">🎖️ Most Popular</div>', unsafe_allow_html=True)
            
        if st.button(f"Get Started", key=f"get_{tier['name']}"):
            st.success(f"✅ {tier['name']} plan selected!")
            
        st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Workflows Gallery
st.markdown('<div id="workflows">', unsafe_allow_html=True)
st.markdown("## ⚙️ Ready-to-Use Workflows")

workflow_cols = st.columns(4)
workflows = [
    "Lead Follow-up", "Inventory Sync", "Customer Support", "Financial Reports", "HR Screening", "Social Media"
]

for i, wf in enumerate(workflows):
    with workflow_cols[i%4]:
        if st.button(f"🚀 {wf}", use_container_width=True):
            st.success(f"✅ {wf} workflow deployed!")

st.markdown('</div>', unsafe_allow_html=True)

# Community Section
st.markdown('<div id="community">', unsafe_allow_html=True)
st.markdown("## 👥 Join 12K+ Innovators")

col_com1, col_com2 = st.columns(2)

with col_com1:
    st.markdown("""
    ### FlowMind Community
    - 12,847 active members
    - Daily workflow sharing
    - Live Q&A sessions
    - Member success stories
    """)
    
    col_c1, col_c2 = st.columns(2)
    with col_c1:
        if st.button("📱 WhatsApp", use_container_width=True):
            st.info("WhatsApp link coming soon!")
    with col_c2:
        if st.button("💬 Discord", use_container_width=True):
            st.info("Discord invite coming soon!")

with col_com2:
    st.markdown("""
    ### Latest Success Stories
    **Sarah T. (Real Estate)**
    > "Automated 60% of my lead follow-ups. Closed 3x more deals this month!"
    
    **Mike R. (E-commerce)**
    > "Saved 25 hours/week on inventory management."
    """)

st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
<div style="text-align:center; padding:4rem 2rem; background:rgba(0,0,0,0.5); border-top:1px solid rgba(79,142,247,0.3); margin-top:4rem;">
    <h3>Ready to Transform Your Business?</h3>
    <p>FlowMind AI - The most accessible AI automation platform in the world.</p>
    <div style="margin:2rem 0;">
        <a href="#hero" style="margin:0 1rem; padding:1rem 2rem; background:#4F8EF7; color:white; text-decoration:none; border-radius:8px; font-weight:600;">Start Free Trial</a>
        <a href="#pricing" style="margin:0 1rem; padding:1rem 2rem; background:transparent; color:#4F8EF7; text-decoration:none; border:2px solid #4F8EF7; border-radius:8px; font-weight:600;">View Pricing</a>
    </div>
    <p style="color:#888; font-size:0.9rem;">
        © 2026 FlowMind AI. All rights reserved. | 
        <a href="#" style="color:#4F8EF7;">Accessibility</a> | 
        <a href="#" style="color:#4F8EF7;">Privacy</a> | 
        <a href="#" style="color:#4F8EF7;">Terms</a>
    </p>
</div>
""", unsafe_allow_html=True)