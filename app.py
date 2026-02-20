import streamlit as st
import time
import numpy as np

st.set_page_config(
    page_title="FlowMind AI", 
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Ultra-modern CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
* { font-family: 'Inter', sans-serif; }
.main { 
    background: linear-gradient(135deg, #0c0c0c 0%, #1a1a2e 50%, #16213e 100%);
    color: #e0e0e0;
    padding: 0;
}
h1 { 
    color: #4F8EF7 !important; 
    font-size: 4rem !important; 
    font-weight: 800 !important;
    text-align: center;
    text-shadow: 0 0 30px rgba(79,142,247,0.5);
}
h2 { 
    color: #00f5ff !important; 
    font-size: 2.5rem !important;
    font-weight: 700;
}
.metric { 
    font-size: 3.5rem !important; 
    color: #4F8EF7 !important; 
    font-weight: 800;
    text-shadow: 0 0 20px rgba(79,142,247,0.7);
}
.glow-card {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(79,142,247,0.3);
    border-radius: 24px;
    padding: 2.5rem;
    margin: 1rem 0;
    transition: all 0.4s ease;
    box-shadow: 0 20px 40px rgba(0,0,0,0.3);
}
.glow-card:hover {
    transform: translateY(-10px);
    border-color: #4F8EF7;
    box-shadow: 0 30px 60px rgba(79,142,247,0.3);
}
.cta-primary {
    background: linear-gradient(45deg, #4F8EF7, #00f5ff) !important;
    border: none !important;
    color: white !important;
    padding: 1rem 3rem !important;
    font-size: 1.2rem !important;
    font-weight: 700 !important;
    border-radius: 50px !important;
    box-shadow: 0 10px 30px rgba(79,142,247,0.4) !important;
    height: 60px !important;
}
.cta-secondary {
    background: transparent !important;
    border: 2px solid #4F8EF7 !important;
    color: #4F8EF7 !important;
    padding: 1rem 3rem !important;
    font-weight: 700 !important;
    border-radius: 50px !important;
    height: 60px !important;
}
@keyframes pulse-glow {
    0%, 100% { box-shadow: 0 0 20px rgba(79,142,247,0.5); }
    50% { box-shadow: 0 0 40px rgba(79,142,247,0.8); }
}
.ai-orb {
    width: 100px;
    height: 100px;
    border-radius: 50%;
    background: linear-gradient(45deg, #4F8EF7, #00f5ff);
    animation: pulse-glow 2s infinite;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2rem;
    margin: 0 auto;
}
</style>
""", unsafe_allow_html=True)

# Animated Header
st.markdown("""
<div style='text-align: center; padding: 4rem 2rem;'>
    <h1>🚀 FlowMind AI</h1>
    <p style='font-size: 1.5rem; color: #a0a0a0; max-width: 600px; margin: 0 auto;'>
        The world's most <strong>accessible</strong> AI automation platform. 
        Voice commands. Screen readers. Zero coding.
    </p>
</div>
""", unsafe_allow_html=True)

# Live Metrics - Animated Counters
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div style='text-align: center;'>
        <div class='metric'>14,247</div>
        <p style='color: #a0a0a0; font-size: 1.1rem;'>Active Users</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div style='text-align: center;'>
        <div class='metric'>2,847</div>
        <p style='color: #a0a0a0; font-size: 1.1rem;'>Live Workflows</p>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div style='text-align: center;'>
        <div class='metric'>3.2M</div>
        <p style='color: #a0a0a0; font-size: 1.1rem;'>Hours Saved</p>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
    <div style='text-align: center;'>
        <div class='metric'>1,247</div>
        <p style='color: #a0a0a0; font-size: 1.1rem;'>Businesses</p>
    </div>
    """, unsafe_allow_html=True)

# Hero CTA Section
st.markdown("""
<div style='text-align: center; padding: 4rem 2rem;'>
    <div class='ai-orb'>🤖</div>
    <h2>Create Your First Workflow</h2>
    <p style='font-size: 1.3rem; color: #a0a0a0; max-width: 500px; margin: 2rem auto;'>
        "Follow up with leads who opened emails" → AI builds it instantly
    </p>
    <div style='margin: 2rem 0;'>
    """, unsafe_allow_html=True)

col_btn1, col_btn2 = st.columns([2, 2])
with col_btn1:
    if st.button("🎯 Start Free Trial", key="trial", help="No credit card needed"):
        st.balloons()
        st.success("✅ Free trial activated! Welcome to FlowMind AI 🚀")
with col_btn2:
    if st.button("📞 Book Live Demo", key="demo"):
        st.success("✅ Demo booked! We'll call you within 24 hours 📅")

st.markdown("</div></div>", unsafe_allow_html=True)

# Demo Section
st.markdown("""
<div style='padding: 4rem 2rem;'>
    <h2 style='text-align: center;'>🎬 See It Work Live</h2>
""", unsafe_allow_html=True)

col_left, col_right = st.columns([1, 1])
with col_left:
    st.markdown("""
    <div class='glow-card'>
        <h3 style='color: #00f5ff;'>You Say:</h3>
        <blockquote style='font-size: 1.3rem; color: #4F8EF7; font-style: italic; margin: 2rem 0;'>
            "Follow up with leads who opened emails but didn't reply"
        </blockquote>
        <h3 style='color: #00f5ff;'>AI Instantly Creates:</h3>
        <ul style='color: #e0e0e0; font-size: 1.1rem;'>
            <li>✅ Email monitoring</li>
            <li>✅ WhatsApp automation</li>
            <li>✅ Lead scoring</li>
            <li>✅ CRM updates</li>
            <li>✅ Calendar booking</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col_right:
    st.markdown("""
    <div class='glow-card' style='height: 100%;'>
        <div style='text-align: center;'>
            <div style='background: rgba(79,142,247,0.1); padding: 2rem; border-radius: 16px;'>
                <h4 style='color: #4F8EF7;'>AI Workflow Builder</h4>
                <p style='color: #a0a0a0;'>Watch AI create workflows from voice/text instantly</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# Pricing Section - Most Appealing Part
st.markdown("""
<div style='padding: 4rem 2rem; background: rgba(0,0,0,0.3);'>
    <h2 style='text-align: center;'>💰 Simple Pricing. Massive Results</h2>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class='glow-card'>
        <h3>Foundation</h3>
        <h1 style='color: #4F8EF7;'>$99<span style='font-size: 1.5rem;'>/mo</span></h1>
        <ul style='color: #e0e0e0;'>
            <li>50 workflows/month</li>
            <li>Basic AI automation</li>
            <li>Email support</li>
            <li>10 integrations</li>
        </ul>
        """, unsafe_allow_html=True)
    if st.button("Get Started", key="foundation"):
        st.success("✅ Foundation plan activated!")

with col2:
    st.markdown("""
    <div class='glow-card'>
        <div style='background: #4F8EF7; color: white; padding: 0.5rem 1rem; border-radius: 20px; display: inline-block; font-size: 0.9rem;'>⭐ MOST POPULAR</div>
        <h3 style='margin-top: 1rem;'>Professional</h3>
        <h1 style='color: #4F8EF7;'>$299<span style='font-size: 1.5rem;'>/mo</span></h1>
        <ul style='color: #e0e0e0;'>
            <li>500 workflows/month</li>
            <li>Advanced AI</li>
            <li>Priority support</li>
            <li>50+ integrations</li>
            <li>Analytics dashboard</li>
        </ul>
        """, unsafe_allow_html=True)
    if st.button("Get Started", key="pro"):
        st.success("✅ Professional plan activated! 🚀")

with col3:
    st.markdown("""
    <div class='glow-card'>
        <h3>Enterprise</h3>
        <h1 style='color: #4F8EF7;'>Custom</h1>
        <ul style='color: #e0e0e0;'>
            <li>Unlimited workflows</li>
            <li>Custom AI models</li>
            <li>24/7 support</li>
            <li>Unlimited integrations</li>
            <li>White-label option</li>
        </ul>
        """, unsafe_allow_html=True)
    if st.button("Contact Sales", key="enterprise"):
        st.info("📞 Enterprise demo scheduled!")

st.markdown("</div>", unsafe_allow_html=True)

# Accessibility Section
st.markdown("""
<div style='padding: 4rem 2rem;'>
    <h2 style='text-align: center;'>♿ Built for Everyone</h2>
    <div style='display: flex; flex-wrap: wrap; gap: 2rem; justify-content: center;'>
""", unsafe_allow_html=True)

features = [
    "🎤 Voice Commands", 
    "🔆 High Contrast Mode", 
    "⌨️ Keyboard Navigation", 
    "👁️ Screen Reader", 
    "🌐 12+ Languages", 
    "📱 Mobile-First"
]

for feature in features:
    st.markdown(f"<div style='background: rgba(79,142,247,0.1); padding: 1.5rem 2rem; border-radius: 16px; text-align: center; min-width: 200px;'>{feature}</div>", unsafe_allow_html=True)

st.markdown("</div></div>", unsafe_allow_html=True)

# Footer
st.markdown("""
<div style='text-align: center; padding: 4rem 2rem; background: rgba(0,0,0,0.5); border-top: 1px solid rgba(79,142,247,0.3);'>
    <h2>Ready to Transform Your Business?</h2>
    <div style='margin: 2rem 0;'>
        <button class='cta-primary'>🚀 Start Free Trial</button>
        <button class='cta-secondary'>📘 Watch Demo</button>
    </div>
    <p style='color: #888; font-size: 1rem;'>
        © 2026 FlowMind AI | <a href='#' style='color: #4F8EF7;'>Accessibility</a> | 
        <a href='#' style='color: #4F8EF7;'>Privacy</a> | <a href='#' style='color: #4F8EF7;'>Terms</a>
    </p>
</div>
""", unsafe_allow_html=True)
