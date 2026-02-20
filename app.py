import streamlit as st

st.set_page_config(
    page_title="FlowMind AI - AI Workflow Automation", 
    page_icon="🔄",
    layout="wide"
)

# Professional Enterprise CSS - Blue Theme
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
* { font-family: 'Inter', sans-serif; }
.main { 
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #334155 100%);
    color: #f1f5f9;
}
h1 { 
    color: #3b82f6 !important; 
    font-size: 3.5rem !important; 
    font-weight: 700 !important;
    text-align: center;
}
h2 { 
    color: #60a5fa !important; 
    font-size: 2.2rem !important;
    font-weight: 600 !important;
}
h3 { 
    color: #94a3b8 !important;
}
.professional-card {
    background: rgba(15, 23, 42, 0.8);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(59, 130, 246, 0.2);
    border-radius: 16px;
    padding: 2rem;
    margin: 1rem 0;
    transition: all 0.3s ease;
}
.professional-card:hover {
    border-color: #3b82f6;
    box-shadow: 0 20px 40px rgba(59, 130, 246, 0.15);
    transform: translateY(-4px);
}
.btn-primary {
    background: linear-gradient(135deg, #3b82f6, #1d4ed8);
    color: white !important;
    border: none !important;
    padding: 12px 32px !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    box-shadow: 0 4px 14px rgba(59, 130, 246, 0.3);
}
.btn-secondary {
    background: transparent !important;
    color: #60a5fa !important;
    border: 2px solid #60a5fa !important;
    padding: 12px 32px !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
}
.metric-pro {
    font-size: 2.8rem;
    font-weight: 700;
    background: linear-gradient(135deg, #3b82f6, #60a5fa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.stats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 2rem;
    margin: 3rem 0;
}
</style>
""", unsafe_allow_html=True)

# Header - Professional
st.markdown("""
<div style="padding: 4rem 2rem 2rem; text-align: center;">
    <h1>FlowMind AI</h1>
    <p style="font-size: 1.4rem; color: #94a3b8; max-width: 600px; margin: 0 auto; line-height: 1.7;">
        Build intelligent workflow automation with natural language. 
        No code required. Enterprise ready.
    </p>
</div>
""", unsafe_allow_html=True)

# Live Stats
st.markdown('<div class="stats-grid">', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem;">
        <div class="metric-pro">24,847</div>
        <p style="color: #94a3b8; margin-top: 0.5rem;">Active Workflows</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem;">
        <div class="metric-pro">847+</div>
        <p style="color: #94a3b8; margin-top: 0.5rem;">Enterprise Clients</p>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem;">
        <div class="metric-pro">12M</div>
        <p style="color: #94a3b8; margin-top: 0.5rem;">Tasks Automated</p>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem;">
        <div class="metric-pro">99.9%</div>
        <p style="color: #94a3b8; margin-top: 0.5rem;">Uptime SLA</p>
    </div>
    """, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Hero CTA
col_btn1, col_btn2 = st.columns([1, 1])
with col_btn1:
    if st.button("Start Free Trial", key="trial", help="14-day free trial"):
        st.success("✅ Trial activated - Welcome to FlowMind AI")
with col_btn2:
    if st.button("Request Demo", key="demo"):
        st.info("📅 Demo scheduled - We'll contact you within 24h")

st.markdown("---")

# Features Section
st.markdown("""
<div style="padding: 4rem 2rem;">
    <h2 style="text-align: center; margin-bottom: 4rem;">Enterprise AI Workflow Automation</h2>
""", unsafe_allow_html=True)

col_features1, col_features2 = st.columns(2)
with col_features1:
    st.markdown("""
    <div class="professional-card">
        <h3>🔄 Natural Language Builder</h3>
        <p style="color: #cbd5e1; line-height: 1.7;">
        "Follow up leads who opened emails but didn't reply" → AI builds complete workflow instantly.
        </p>
    </div>
    <div class="professional-card">
        <h3>⚡ 300+ Integrations</h3>
        <p style="color: #cbd5e1;">CRM, Email, WhatsApp, Slack, Google Workspace, databases, custom APIs.</p>
    </div>
    """, unsafe_allow_html=True)

with col_features2:
    st.markdown("""
    <div class="professional-card">
        <h3>🤖 AI Decision Engine</h3>
        <p style="color: #cbd5e1;">
        Intelligent routing, conditional logic, sentiment analysis, priority scoring - all AI-powered.
        </p>
    </div>
    <div class="professional-card">
        <h3>🔒 Enterprise Security</h3>
        <p style="color: #cbd5e1;">SOC2, GDPR, HIPAA ready. Role-based access. Audit logs. Private cloud.</p>
    </div>
    """, unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# Pricing - Professional
st.markdown("""
<div style="padding: 4rem 2rem; background: rgba(15, 23, 42, 0.5); margin: 4rem 0;">
    <h2 style="text-align: center; margin-bottom: 3rem;">Simple, Predictable Pricing</h2>
""", unsafe_allow_html=True)

col_price1, col_price2, col_price3 = st.columns(3)
with col_price1:
    st.markdown("""
    <div class="professional-card" style="text-align: center;">
        <h3>Starter</h3>
        <h1 style="color: #3b82f6; font-size: 2.5rem;">$99<span style="font-size: 1.2rem;">/mo</span></h1>
        <ul style="color: #94a3b8; text-align: left;">
            <li>100 workflows/month</li>
            <li>10,000 tasks</li>
            <li>Basic integrations</li>
            <li>Email support</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Get Started", key="starter"):
        st.success("Starter plan activated")

with col_price2:
    st.markdown("""
    <div class="professional-card" style="text-align: center; position: relative;">
        <div style="position: absolute; top: -15px; left: 50%; transform: translateX(-50%); 
                    background: #3b82f6; color: white; padding: 8px 24px; border-radius: 25px; 
                    font-size: 0.9rem; font-weight: 600;">MOST POPULAR</div>
        <h3>Professional</h3>
        <h1 style="color: #3b82f6; font-size: 2.5rem;">$299<span style="font-size: 1.2rem;">/mo</span></h1>
        <ul style="color: #94a3b8; text-align: left;">
            <li>1,000 workflows/month</li>
            <li>100,000 tasks</li>
            <li>50+ integrations</li>
            <li>Priority support</li>
            <li>Analytics dashboard</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Get Started", key="pro"):
        st.success("Professional plan activated")

with col_price3:
    st.markdown("""
    <div class="professional-card" style="text-align: center;">
        <h3>Enterprise</h3>
        <h1 style="color: #3b82f6;">Custom</h1>
        <ul style="color: #94a3b8; text-align: left;">
            <li>Unlimited workflows</li>
            <li>Custom integrations</li>
            <li>24/7 support</li>
            <li>Private deployment</li>
            <li>Dedicated manager</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Contact Us", key="enterprise"):
        st.info("Enterprise proposal sent to sales team")

st.markdown("</div>", unsafe_allow_html=True)

# Use Cases
st.markdown("""
<div style="padding: 4rem 2rem;">
    <h2 style="text-align: center;">Trusted by Leading Teams</h2>
""", unsafe_allow_html=True)

use_cases = [
    ("🏢 Sales", "Lead nurturing, follow-ups, CRM sync"),
    ("💼 Marketing", "Email campaigns, social automation"),
    ("🔧 Operations", "Inventory, procurement, reporting"),
    ("💻 IT", "User onboarding, ticket routing"),
    ("🏥 Healthcare", "Patient follow-up, appointment scheduling")
]

cols = st.columns(5)
for i, (icon, desc) in enumerate(use_cases):
    with cols[i]:
        st.markdown(f"""
        <div class="professional-card" style="text-align: center; height: 120px;">
            <div style="font-size: 2rem; margin-bottom: 1rem;">{icon}</div>
            <p style="color: #94a3b8; font-size: 0.9rem;">{desc}</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("""
<div style="padding: 4rem 2rem; text-align: center; background: rgba(15, 23, 42, 0.8); border-top: 1px solid rgba(59, 130, 246, 0.2);">
    <h2>Ready to automate your workflows?</h2>
    <div style="margin: 2rem 0;">
    """, unsafe_allow_html=True)

col_final1, col_final2 = st.columns([1, 1])
with col_final1:
    if st.button("Start 14-day Free Trial", key="final_trial"):
        st.balloons()
with col_final2:
    if st.button("Book Demo Call", key="final_demo"):
        st.success("Demo scheduled!")

st.markdown("""
    </div>
    <p style="color: #64748b; font-size: 0.95rem;">
        © 2026 FlowMind AI. All rights reserved. | 
        <a href="#" style="color: #60a5fa;">Privacy</a> | 
        <a href="#" style="color: #60a5fa;">Security</a> | 
        <a href="#" style="color: #60a5fa;">Terms</a>
    </p>
</div>
""", unsafe_allow_html=True)
