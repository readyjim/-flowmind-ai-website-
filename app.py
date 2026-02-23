import streamlit as st

st.set_page_config(
    page_title="FlowMind AI", 
    page_icon="🔄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# HOSTINGER/N26 GLASSMorphism CSS - 60fps Smooth
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
* { 
    font-family: 'Inter', -apple-system, sans-serif !important; 
    scroll-behavior: smooth;
}
html, body {
    background: linear-gradient(135deg, #0a0e1a 0%, #1a1d2e 50%, #16213e 100%) !important;
    background-attachment: fixed !important;
}
.main { 
    background: transparent !important;
    padding: 0 !important;
}
.glass-card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(25px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 24px;
    padding: 2.5rem;
    margin: 1rem 0;
    transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    position: relative;
    overflow: hidden;
}
.glass-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(79, 70, 229, 0.4), transparent);
}
.glass-card:hover {
    transform: translateY(-12px) scale(1.02);
    border: 1px solid rgba(79, 70, 229, 0.5);
    box-shadow: 0 32px 64px rgba(79, 70, 229, 0.15);
}
h1 { 
    font-size: clamp(2.5rem, 6vw, 5rem) !important;
    font-weight: 700 !important;
    background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 50%, #EC4899 100%);
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    background-clip: text !important;
    text-align: center;
    margin-bottom: 1.5rem !important;
}
h2 { 
    font-size: clamp(1.5rem, 4vw, 2.5rem) !important;
    font-weight: 600 !important;
    background: linear-gradient(135deg, #60A5FA 0%, #A78BFA 100%);
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    text-align: center;
    margin-bottom: 3rem !important;
}
.btn-modern {
    background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%) !important;
    border: none !important;
    color: white !important;
    padding: 16px 32px !important;
    border-radius: 16px !important;
    font-weight: 600 !important;
    font-size: 1.1rem !important;
    box-shadow: 0 12px 32px rgba(79, 70, 229, 0.4) !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
    height: 60px !important;
}
.btn-modern:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 20px 40px rgba(79, 70, 229, 0.5) !important;
}
.metric-glow {
    font-size: clamp(2rem, 5vw, 3.5rem) !important;
    font-weight: 700 !important;
    background: linear-gradient(135deg, #4F46E5, #EC4899);
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
}
.workflow-badge {
    background: rgba(79, 70, 229, 0.2);
    backdrop-filter: blur(10px);
    color: #A78BFA;
    padding: 8px 16px;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 600;
    border: 1px solid rgba(167, 139, 250, 0.3);
}
.section-container {
    max-width: 1400px;
    margin: 0 auto;
    padding: 6rem 2rem;
}
@media (max-width: 768px) {
    .section-container { padding: 4rem 1.5rem; }
    .glass-card { margin: 1rem 0 !important; padding: 2rem !important; }
}
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
}
.floating { animation: float 3s ease-in-out infinite; }
</style>
""", unsafe_allow_html=True)

# HERO SECTION - Hostinger Style
st.markdown("""
<div class="section-container" style="text-align: center; padding-top: 8rem !important;">
    <h1 class="floating">FlowMind AI</h1>
    <p style="font-size: clamp(1.1rem, 2.5vw, 1.4rem); color: rgba(255,255,255,0.8); 
               max-width: 800px; margin: 0 auto 4rem; line-height: 1.8;">
        Build production-ready AI workflows in seconds. No code. Enterprise-grade. 
        <strong>Deploy instantly with 60+ pre-built templates.</strong>
    </p>
</div>
""", unsafe_allow_html=True)

# STATS - Glass Cards
st.markdown("""
<div class="section-container" style="background: rgba(0,0,0,0.3); border-radius: 24px; margin: 4rem 0;">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 2rem; padding: 4rem 0;">
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div style="text-align: center;">
        <div class="metric-glow">28K+</div>
        <div style="color: rgba(255,255,255,0.7); margin-top: 0.5rem; font-size: 1rem;">Active Workflows</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="text-align: center;">
        <div class="metric-glow">1.2K+</div>
        <div style="color: rgba(255,255,255,0.7); margin-top: 0.5rem; font-size: 1rem;">Enterprise Teams</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="text-align: center;">
        <div class="metric-glow">18M</div>
        <div style="color: rgba(255,255,255,0.7); margin-top: 0.5rem; font-size: 1rem;">Tasks Automated</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div style="text-align: center;">
        <div class="metric-glow">99.99%</div>
        <div style="color: rgba(255,255,255,0.7); margin-top: 0.5rem; font-size: 1rem;">Uptime SLA</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div></div>", unsafe_allow_html=True)

# WORKFLOWS SECTION - Both Workflows
st.markdown("""
<div class="section-container">
    <h2>🚀 Production-Ready AI Workflows</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(380px, 1fr)); gap: 2rem; margin-top: 4rem;">
""", unsafe_allow_html=True)

# WORKFLOW 1 - DeepSeek
st.markdown("""
    <div class="glass-card">
        <div style="display: flex; align-items: center; margin-bottom: 2rem;">
            <span class="workflow-badge">🐋🤖 DeepSeek AI Agent</span>
        </div>
        <h3 style="font-size: 1.5rem; color: white; margin-bottom: 1.5rem;">Telegram + LONG TERM Memory</h3>
        <ul style="color: rgba(255,255,255,0.8); padding-left: 1.5rem; margin-bottom: 2rem; line-height: 1.7;">
            <li>✅ DeepSeek-R1 reasoning model</li>
            <li>✅ Voice & audio processing 🎤</li>
            <li>✅ Image recognition 🖼️</li>
            <li>✅ Google Docs memory 🧠</li>
            <li>✅ User validation system</li>
        </ul>
    """, unsafe_allow_html=True)
if st.button("🚀 Deploy DeepSeek Workflow", key="deepseek_deploy"):
    st.success("✅ DeepSeek workflow deployed!")
    st.balloons()
st.markdown("</div>", unsafe_allow_html=True)

# WORKFLOW 2 - AI Agent
st.markdown("""
    <div class="glass-card">
        <div style="display: flex; align-items: center; margin-bottom: 2rem;">
            <span class="workflow-badge">🤖🧠 AI Agent Chatbot</span>
        </div>
        <h3 style="font-size: 1.5rem; color: white; margin-bottom: 1.5rem;">Memory + Notes + Telegram</h3>
        <ul style="color: rgba(255,255,255,0.8); padding-left: 1.5rem; margin-bottom: 2rem; line-height: 1.7;">
            <li>✅ GPT-4o-mini + DeepSeek-V3</li>
            <li>✅ Dual memory system 🧠📝</li>
            <li>✅ Advanced AI tools</li>
            <li>✅ Google Docs storage</li>
            <li>✅ Telegram integration</li>
        </ul>
    """, unsafe_allow_html=True)
if st.button("🚀 Deploy AI Agent Workflow", key="ai_agent_deploy"):
    st.success("✅ AI Agent workflow deployed!")
    st.balloons()
st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
    </div>
</div>
""", unsafe_allow_html=True)

# PRICING - Hostinger Style
st.markdown("""
<div class="section-container" style="background: rgba(0,0,0,0.4); border-radius: 24px; padding: 6rem 2rem !important;">
    <h2>💎 Simple, Transparent Pricing</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 2rem; margin-top: 4rem;">
""", unsafe_allow_html=True)

pricing = [
    {"name": "Starter", "price": "$20", "features": ["50 workflows", "5K tasks", "10 integrations"]},
    {"name": "Pro ⭐", "price": "$35", "features": ["250 workflows", "25K tasks", "25+ integrations", "Analytics"]},
    {"name": "Business", "price": "$50", "features": ["500 workflows", "50K tasks", "Unlimited integrations", "Team features"]}
]

for plan in pricing:
    st.markdown(f"""
    <div class="glass-card" style="text-align: center;">
        <h3 style="color: white; margin-bottom: 1rem;">{plan['name']}</h3>
        <h1 style="font-size: 3rem; background: linear-gradient(135deg, #4F46E5, #EC4899); 
                    -webkit-background-clip: text; -webkit-text-fill-color: transparent; 
                    margin: 1rem 0;">{plan['price']}<span style="font-size: 1.2rem;">/mo</span></h1>
        <ul style="color: rgba(255,255,255,0.8); text-align: left; padding-left: 0; margin: 2rem 0;">
    """, unsafe_allow_html=True)
    for feature in plan["features"]:
        st.markdown(f"<li style='margin-bottom: 0.8rem; padding-left: 1.5rem;'>• {feature}</li>", unsafe_allow_html=True)
    st.markdown("</ul>", unsafe_allow_html=True)
    if st.button(f"Get {plan['name']} Plan", key=f"plan_{plan['name'].lower()}", help="14-day free trial"):
        st.success(f"{plan['name']} activated!")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("</div></div>", unsafe_allow_html=True)

# FINAL CTA
st.markdown("""
<div class="section-container" style="text-align: center; padding: 6rem 2rem;">
    <h2>Ready to transform your workflows?</h2>
    <p style="color: rgba(255,255,255,0.8); font-size: 1.2rem; margin-bottom: 3rem;">
        Deploy enterprise AI automation in seconds
    </p>
""", unsafe_allow_html=True)

col_final1, col_final2 = st.columns([1,1])
with col_final1:
    if st.button("🚀 Start 14-Day Free Trial", key="final_trial"):
        st.balloons()
        st.success("Welcome to FlowMind AI! 🎉")
with col_final2:
    if st.button("📋 See All 60+ Workflows", key="all_workflows"):
        st.info("Explore complete workflow library!")

st.markdown("""
    <p style="color: rgba(255,255,255,0.5); font-size: 0.95rem; margin-top: 3rem;">
        © 2026 FlowMind AI | Enterprise AI workflow automation
    </p>
</div>
""", unsafe_allow_html=True)

