import streamlit as st

st.set_page_config(
    page_title="FlowMind AI", 
    page_icon="🔄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Oracle-Style Enterprise CSS - Perfect Mobile Spacing
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
* { font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; }
.main { 
    background: linear-gradient(145deg, #0f0f23 0%, #1a1a2a 50%, #2d2d44 100%);
    color: #e2e8f0;
    padding: 0 !important;
    margin: 0 !important;
}
.section-padding {
    padding: 6rem 2rem !important;
    max-width: 1400px;
    margin: 0 auto !important;
}
.hero-section {
    padding: 8rem 2rem 6rem !important;
    text-align: center !important;
}
h1 { 
    font-size: clamp(2.5rem, 5vw, 4rem) !important;
    font-weight: 700 !important;
    background: linear-gradient(135deg, #4299e1, #63b3ed);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 1.5rem !important;
    line-height: 1.2 !important;
}
h2 { 
    font-size: clamp(1.8rem, 3vw, 2.5rem) !important;
    font-weight: 600 !important;
    color: #cbd5e1 !important;
    margin-bottom: 3rem !important;
}
.hero-subtitle {
    font-size: clamp(1.1rem, 2vw, 1.4rem) !important;
    color: #94a3b8 !important;
    max-width: 700px !important;
    margin: 0 auto 3rem !important;
    line-height: 1.7 !important;
}
.card-enterprise {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(66, 153, 225, 0.2);
    border-radius: 20px;
    padding: 2.5rem;
    margin: 1.5rem 0;
    transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    height: 100%;
}
.card-enterprise:hover {
    transform: translateY(-8px);
    border-color: #4299e1;
    box-shadow: 0 25px 50px rgba(66, 153, 225, 0.15);
}
.cta-enterprise {
    background: linear-gradient(135deg, #4299e1, #3182ce);
    color: white !important;
    border: none !important;
    padding: 14px 36px !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    font-size: 1.05rem !important;
    box-shadow: 0 8px 25px rgba(66, 153, 225, 0.3);
    width: 100% !important;
    height: 56px !important;
}
.metric-oracle {
    font-size: clamp(2rem, 4vw, 3rem) !important;
    font-weight: 700 !important;
    background: linear-gradient(135deg, #4299e1, #63b3ed);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.stats-row {
    display: flex;
    justify-content: center;
    gap: 3rem;
    flex-wrap: wrap;
    margin: 4rem 0;
}
.stat-item {
    text-align: center;
    padding: 2rem;
    flex: 1;
    min-width: 200px;
}
.pricing-badge {
    position: absolute;
    top: -12px;
    left: 50%;
    transform: translateX(-50%);
    background: linear-gradient(135deg, #4299e1, #3182ce);
    color: white;
    padding: 6px 20px;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
}
@media (max-width: 768px) {
    .section-padding { padding: 4rem 1.5rem !important; }
    .hero-section { padding: 6rem 1.5rem 4rem !important; }
    .stats-row { gap: 2rem; }
}
</style>
""", unsafe_allow_html=True)

# Hero Section - Oracle Style
st.markdown("""
<div class="hero-section">
    <h1>FlowMind AI</h1>
    <p class="hero-subtitle">
        Enterprise-grade AI workflow automation powered by natural language. 
        Build complex automations in seconds. No code required.
    </p>
</div>
""", unsafe_allow_html=True)

# Stats Row - Perfect Spacing
st.markdown("""
<div style="background: rgba(0,0,0,0.3); padding: 1px 0;">
    <div class="section-padding">
        <div class="stats-row">
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div class="stat-item">
        <div class="metric-oracle">28K+</div>
        <div style="color: #94a3b8; font-size: 0.95rem; margin-top: 0.5rem;">Active Workflows</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="stat-item">
        <div class="metric-oracle">1.2K+</div>
        <div style="color: #94a3b8; font-size: 0.95rem; margin-top: 0.5rem;">Enterprise Teams</div>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="stat-item">
        <div class="metric-oracle">18M</div>
        <div style="color: #94a3b8; font-size: 0.95rem; margin-top: 0.5rem;">Tasks Automated</div>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
    <div class="stat-item">
        <div class="metric-oracle">99.99%</div>
        <div style="color: #94a3b8; font-size: 0.95rem; margin-top: 0.5rem;">Uptime SLA</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div></div>", unsafe_allow_html=True)

# CTA Section
col_cta1, col_cta2 = st.columns([2, 1])
with col_cta1:
    st.markdown("""
    <div class="section-padding" style="padding-top: 2rem !important;">
        <h2 style="text-align: center;">Start building intelligent workflows today</h2>
    </div>
    """, unsafe_allow_html=True)
with col_cta2:
    st.markdown("""
    <div style="padding: 2rem;">
    """, unsafe_allow_html=True)
    if st.button("14-Day Free Trial", key="trial"):
        st.success("✅ Trial activated!")
    if st.button("Request Demo", key="demo"):
        st.info("📅 Demo scheduled!")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")

# Features Grid - Oracle Layout
st.markdown("""
<div class="section-padding">
    <h2 style="text-align: center;">Enterprise AI Workflow Platform</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 2rem; margin-top: 4rem;">
""", unsafe_allow_html=True)

features = [
    ("🎯 Natural Language Builder", "Type your workflow requirements → AI generates complete automation instantly", "No coding required"),
    ("🔗 300+ Integrations", "CRM, Marketing, Communication, Database, Custom APIs", "Pre-built connectors"),
    ("🤖 Intelligent Decisioning", "AI-powered routing, sentiment analysis, lead scoring", "Dynamic execution")
]

for title, desc1, desc2 in features:
    st.markdown(f"""
    <div class="card-enterprise">
        <h3 style="margin-bottom: 1.5rem; color: #4299e1;">{title}</h3>
        <p style="color: #94a3b8; margin-bottom: 1rem; line-height: 1.6;">{desc1}</p>
        <p style="color: #64748b; font-size: 0.95rem;">{desc2}</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div></div>", unsafe_allow_html=True)

# Pricing Section - Perfect Mobile Spacing
st.markdown("""
<div class="section-padding" style="background: rgba(15, 15, 35, 0.7); margin: 4rem -2rem; padding: 6rem 2rem !important;">
    <h2 style="text-align: center;">Simple, Predictable Pricing</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 2rem; margin-top: 4rem; max-width: 1200px; margin-left: auto; margin-right: auto;">
""", unsafe_allow_html=True)

# $20 Plan
st.markdown("""
    <div class="card-enterprise" style="text-align: center;">
        <h3>Starter</h3>
        <h1 style="font-size: 3rem; color: #4299e1; margin: 1rem 0;">$20<span style="font-size: 1.2rem; font-weight: 400;">/mo</span></h1>
        <ul style="color: #94a3b8; text-align: left; padding-left: 0; margin: 2rem 0;">
            <li style="margin-bottom: 0.8rem;">• 50 workflows/month</li>
            <li style="margin-bottom: 0.8rem;">• 5,000 tasks</li>
            <li style="margin-bottom: 0.8rem;">• 10 integrations</li>
            <li style="margin-bottom: 0.8rem;">• Email support</li>
        </ul>
    """, unsafe_allow_html=True)
if st.button("Choose $20 Plan", key="starter20"):
    st.success("Starter plan selected!")
st.markdown("</div>", unsafe_allow_html=True)

# $35 Plan - Most Popular
st.markdown("""
    <div class="card-enterprise" style="text-align: center; position: relative;">
        <div class="pricing-badge">⭐ MOST POPULAR</div>
        <h3>Professional</h3>
        <h1 style="font-size: 3rem; color: #4299e1; margin: 1rem 0;">$35<span style="font-size: 1.2rem; font-weight: 400;">/mo</span></h1>
        <ul style="color: #94a3b8; text-align: left; padding-left: 0; margin: 2rem 0;">
            <li style="margin-bottom: 0.8rem;">• 250 workflows/month</li>
            <li style="margin-bottom: 0.8rem;">• 25,000 tasks</li>
            <li style="margin-bottom: 0.8rem;">• 25+ integrations</li>
            <li style="margin-bottom: 0.8rem;">• Priority support</li>
            <li style="margin-bottom: 0.8rem;">• Analytics dashboard</li>
        </ul>
    """, unsafe_allow_html=True)
if st.button("Choose $35 Plan", key="pro35"):
    st.success("Professional plan selected!")
st.markdown("</div>", unsafe_allow_html=True)

# $50 Plan
st.markdown("""
    <div class="card-enterprise" style="text-align: center;">
        <h3>Business</h3>
        <h1 style="font-size: 3rem; color: #4299e1; margin: 1rem 0;">$50<span style="font-size: 1.2rem; font-weight: 400;">/mo</span></h1>
        <ul style="color: #94a3b8; text-align: left; padding-left: 0; margin: 2rem 0;">
            <li style="margin-bottom: 0.8rem;">• 500 workflows/month</li>
            <li style="margin-bottom: 0.8rem;">• 50,000 tasks</li>
            <li style="margin-bottom: 0.8rem;">• Unlimited integrations</li>
            <li style="margin-bottom: 0.8rem;">• Phone support</li>
            <li style="margin-bottom: 0.8rem;">• Team features</li>
        </ul>
    """, unsafe_allow_html=True)
if st.button("Choose $50 Plan", key="business50"):
    st.success("Business plan selected!")
st.markdown("</div></div>", unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="section-padding" style="background: rgba(15, 15, 35, 0.9); text-align: center; margin-top: 4rem;">
    <h2>Ready to transform your workflows?</h2>
    <div style="margin: 3rem 0;">
    """, unsafe_allow_html=True)

if st.button("🚀 Start 14-Day Free Trial", key="final_trial"):
    st.balloons()
st.markdown("""
    </div>
    <p style="color: #64748b; font-size: 0.95rem;">
        © 2026 FlowMind AI. Enterprise-grade workflow automation. 
        GDPR & SOC2 compliant.
    </p>
</div>
""", unsafe_allow_html=True)
