import streamlit as st

st.set_page_config(
    page_title="FlowMind AI", 
    page_icon="🔄",
    layout="wide"
)

# CLEAN BLACK DESIGN CSS - Perfect & Pleasing
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
* { font-family: 'Inter', sans-serif; }
.main { 
    background: #000000 !important;
    color: #ffffff !important;
    padding: 0 !important;
}
.stApp { background: #000000 !important; }
h1 { 
    color: #ffffff !important; 
    font-size: 3.5rem !important; 
    font-weight: 700 !important;
    text-align: center;
    margin-bottom: 1rem !important;
}
h2 { 
    color: #a0a0a0 !important; 
    font-size: 2rem !important;
    text-align: center;
    margin-bottom: 2.5rem !important;
}
.clean-card {
    background: #1a1a1a !important;
    border: 1px solid #333333 !important;
    border-radius: 16px !important;
    padding: 2rem !important;
    margin: 1rem 0 !important;
    transition: all 0.3s ease !important;
}
.clean-card:hover {
    border-color: #4a90e2 !important;
    box-shadow: 0 10px 30px rgba(74, 144, 226, 0.2) !important;
}
.btn-clean {
    background: linear-gradient(135deg, #4a90e2, #357abd) !important;
    color: white !important;
    border: none !important;
    padding: 14px 28px !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    width: 100% !important;
    margin-top: 1rem !important;
    transition: all 0.3s ease !important;
}
.btn-clean:hover {
    background: linear-gradient(135deg, #357abd, #2a6099) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(74, 144, 226, 0.3) !important;
}
.metric-big {
    font-size: 3rem !important;
    color: #4a90e2 !important;
    font-weight: 700 !important;
    text-align: center;
}
.section-padding {
    padding: 4rem 2rem !important;
    max-width: 1200px;
    margin: 0 auto !important;
}
@media (max-width: 768px) {
    .section-padding { padding: 3rem 1.5rem !important; }
    h1 { font-size: 2.5rem !important; }
}
</style>
""", unsafe_allow_html=True)

# HERO SECTION - Clean Black
st.markdown("""
<div class="section-padding" style="text-align: center;">
    <h1>FlowMind AI</h1>
    <p style="font-size: 1.3rem; color: #a0a0a0; max-width: 700px; margin: 0 auto 3rem; line-height: 1.7;">
        AI workflow automation that just works. Deploy production-ready templates instantly.
    </p>
</div>
""", unsafe_allow_html=True)

# STATS ROW
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div class="clean-card" style="text-align: center; padding: 2rem;">
        <div class="metric-big">28K+</div>
        <p style="color: #808080; margin-top: 0.5rem;">Active Workflows</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="clean-card" style="text-align: center; padding: 2rem;">
        <div class="metric-big">1.2K+</div>
        <p style="color: #808080; margin-top: 0.5rem;">Teams</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="clean-card" style="text-align: center; padding: 2rem;">
        <div class="metric-big">18M</div>
        <p style="color: #808080; margin-top: 0.5rem;">Tasks</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="clean-card" style="text-align: center; padding: 2rem;">
        <div class="metric-big">99.9%</div>
        <p style="color: #808080; margin-top: 0.5rem;">Uptime</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div style="height: 3rem;"></div>', unsafe_allow_html=True)

# WORKFLOWS SECTION - Both Workflows
st.markdown("""
<div class="section-padding">
    <h2>Production Workflows</h2>
""", unsafe_allow_html=True)

col_w1, col_w2 = st.columns(2)

with col_w1:
    st.markdown("""
    <div class="clean-card">
        <h3 style="color: #4a90e2; margin-bottom: 1rem;">🐋 DeepSeek AI Agent</h3>
        <p style="color: #a0a0a0; margin-bottom: 1.5rem;">
        Telegram bot with long-term memory, voice support, and DeepSeek-R1 reasoning.
        </p>
        <ul style="color: #808080; padding-left: 1.5rem; margin-bottom: 1.5rem;">
            <li>✅ Voice & image processing</li>
            <li>✅ Google Docs memory</li>
            <li>✅ DeepSeek-R1 model</li>
        </ul>
    """, unsafe_allow_html=True)
    if st.button("Deploy DeepSeek", key="deepseek", help="Workflow ID: rtsvydad1MOCryia"):
        st.success("✅ DeepSeek workflow deployed!")
        st.balloons()

with col_w2:
    st.markdown("""
    <div class="clean-card">
        <h3 style="color: #4a90e2; margin-bottom: 1rem;">🤖 AI Agent Chatbot</h3>
        <p style="color: #a0a0a0; margin-bottom: 1.5rem;">
        Advanced AI agent with dual memory (notes + long-term) and Telegram integration.
        </p>
        <ul style="color: #808080; padding-left: 1.5rem; margin-bottom: 1.5rem;">
            <li>✅ GPT-4o-mini + DeepSeek-V3</li>
            <li>✅ Dual memory system</li>
            <li>✅ Google Docs storage</li>
        </ul>
    """, unsafe_allow_html=True)
    if st.button("Deploy AI Agent", key="aiagent", help="Workflow ID: QJZLBn9L6NbmjmLK"):
        st.success("✅ AI Agent workflow deployed!")
        st.balloons()

st.markdown("</div>", unsafe_allow_html=True)

# PRICING SECTION
st.markdown("""
<div class="section-padding" style="background: #111111;">
    <h2 style="color: #ffffff !important;">Simple Pricing</h2>
""", unsafe_allow_html=True)

col_p1, col_p2, col_p3 = st.columns(3)

with col_p1:
    st.markdown("""
    <div class="clean-card" style="text-align: center;">
        <h3>Starter</h3>
        <h1 style="color: #4a90e2; font-size: 2.5rem;">$20<span style="font-size: 1.2rem;">/mo</span></h1>
        <ul style="color: #808080; text-align: left; padding-left: 0;">
            <li>• 50 workflows/mo</li>
            <li>• 5K tasks</li>
            <li>• 10 integrations</li>
        </ul>
    """, unsafe_allow_html=True)
    if st.button("Get Started", key="starter"):
        st.success("Starter plan activated!")

with col_p2:
    st.markdown("""
    <div class="clean-card" style="text-align: center; position: relative;">
        <div style="position: absolute; top: -10px; left: 50%; transform: translateX(-50%);
                    background: #4a90e2; color: white; padding: 4px 16px; 
                    border-radius: 20px; font-size: 0.8rem;">MOST POPULAR</div>
        <h3>Pro</h3>
        <h1 style="color: #4a90e2; font-size: 2.5rem;">$35<span style="font-size: 1.2rem;">/mo</span></h1>
        <ul style="color: #808080; text-align: left; padding-left: 0;">
            <li>• 250 workflows/mo</li>
            <li>• 25K tasks</li>
            <li>• Priority support</li>
            <li>• Analytics</li>
        </ul>
    """, unsafe_allow_html=True)
    if st.button("Get Pro", key="pro"):
        st.success("Pro plan activated!")

with col_p3:
    st.markdown("""
    <div class="clean-card" style="text-align: center;">
        <h3>Business</h3>
        <h1 style="color: #4a90e2; font-size: 2.5rem;">$50<span style="font-size: 1.2rem;">/mo</span></h1>
        <ul style="color: #808080; text-align: left; padding-left: 0;">
            <li>• 500 workflows/mo</li>
            <li>• 50K tasks</li>
            <li>• Unlimited integrations</li>
            <li>• Team features</li>
        </ul>
    """, unsafe_allow_html=True)
    if st.button("Get Business", key="business"):
        st.success("Business plan activated!")

st.markdown("</div>", unsafe_allow_html=True)

# FINAL CTA
st.markdown("""
<div class="section-padding" style="text-align: center; background: #1a1a1a; border-radius: 16px;">
    <h2>Ready to automate?</h2>
    <p style="color: #a0a0a0; font-size: 1.2rem; margin-bottom: 2.5rem;">
        Deploy your first AI workflow in 30 seconds
    </p>
""", unsafe_allow_html=True)

if st.button("🚀 Start Free Trial (No Card)", key="final_trial"):
    st.balloons()
    st.success("Welcome to FlowMind AI! Trial activated!")

st.markdown("""
    <p style="color: #808080; margin-top: 2rem;">
        © 2026 FlowMind AI • Production AI workflows
    </p>
</div>
""", unsafe_allow_html=True)import streamlit as st

st.set_page_config(
    page_title="FlowMind AI", 
    page_icon="🔄",
    layout="wide"
)

# CLEAN BLACK DESIGN CSS - Perfect & Pleasing
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
* { font-family: 'Inter', sans-serif; }
.main { 
    background: #000000 !important;
    color: #ffffff !important;
    padding: 0 !important;
}
.stApp { background: #000000 !important; }
h1 { 
    color: #ffffff !important; 
    font-size: 3.5rem !important; 
    font-weight: 700 !important;
    text-align: center;
    margin-bottom: 1rem !important;
}
h2 { 
    color: #a0a0a0 !important; 
    font-size: 2rem !important;
    text-align: center;
    margin-bottom: 2.5rem !important;
}
.clean-card {
    background: #1a1a1a !important;
    border: 1px solid #333333 !important;
    border-radius: 16px !important;
    padding: 2rem !important;
    margin: 1rem 0 !important;
    transition: all 0.3s ease !important;
}
.clean-card:hover {
    border-color: #4a90e2 !important;
    box-shadow: 0 10px 30px rgba(74, 144, 226, 0.2) !important;
}
.btn-clean {
    background: linear-gradient(135deg, #4a90e2, #357abd) !important;
    color: white !important;
    border: none !important;
    padding: 14px 28px !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    width: 100% !important;
    margin-top: 1rem !important;
    transition: all 0.3s ease !important;
}
.btn-clean:hover {
    background: linear-gradient(135deg, #357abd, #2a6099) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(74, 144, 226, 0.3) !important;
}
.metric-big {
    font-size: 3rem !important;
    color: #4a90e2 !important;
    font-weight: 700 !important;
    text-align: center;
}
.section-padding {
    padding: 4rem 2rem !important;
    max-width: 1200px;
    margin: 0 auto !important;
}
@media (max-width: 768px) {
    .section-padding { padding: 3rem 1.5rem !important; }
    h1 { font-size: 2.5rem !important; }
}
</style>
""", unsafe_allow_html=True)

# HERO SECTION - Clean Black
st.markdown("""
<div class="section-padding" style="text-align: center;">
    <h1>FlowMind AI</h1>
    <p style="font-size: 1.3rem; color: #a0a0a0; max-width: 700px; margin: 0 auto 3rem; line-height: 1.7;">
        AI workflow automation that just works. Deploy production-ready templates instantly.
    </p>
</div>
""", unsafe_allow_html=True)

# STATS ROW
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div class="clean-card" style="text-align: center; padding: 2rem;">
        <div class="metric-big">28K+</div>
        <p style="color: #808080; margin-top: 0.5rem;">Active Workflows</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="clean-card" style="text-align: center; padding: 2rem;">
        <div class="metric-big">1.2K+</div>
        <p style="color: #808080; margin-top: 0.5rem;">Teams</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="clean-card" style="text-align: center; padding: 2rem;">
        <div class="metric-big">18M</div>
        <p style="color: #808080; margin-top: 0.5rem;">Tasks</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="clean-card" style="text-align: center; padding: 2rem;">
        <div class="metric-big">99.9%</div>
        <p style="color: #808080; margin-top: 0.5rem;">Uptime</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div style="height: 3rem;"></div>', unsafe_allow_html=True)

# WORKFLOWS SECTION - Both Workflows
st.markdown("""
<div class="section-padding">
    <h2>Production Workflows</h2>
""", unsafe_allow_html=True)

col_w1, col_w2 = st.columns(2)

with col_w1:
    st.markdown("""
    <div class="clean-card">
        <h3 style="color: #4a90e2; margin-bottom: 1rem;">🐋 DeepSeek AI Agent</h3>
        <p style="color: #a0a0a0; margin-bottom: 1.5rem;">
        Telegram bot with long-term memory, voice support, and DeepSeek-R1 reasoning.
        </p>
        <ul style="color: #808080; padding-left: 1.5rem; margin-bottom: 1.5rem;">
            <li>✅ Voice & image processing</li>
            <li>✅ Google Docs memory</li>
            <li>✅ DeepSeek-R1 model</li>
        </ul>
    """, unsafe_allow_html=True)
    if st.button("Deploy DeepSeek", key="deepseek", help="Workflow ID: rtsvydad1MOCryia"):
        st.success("✅ DeepSeek workflow deployed!")
        st.balloons()

with col_w2:
    st.markdown("""
    <div class="clean-card">
        <h3 style="color: #4a90e2; margin-bottom: 1rem;">🤖 AI Agent Chatbot</h3>
        <p style="color: #a0a0a0; margin-bottom: 1.5rem;">
        Advanced AI agent with dual memory (notes + long-term) and Telegram integration.
        </p>
        <ul style="color: #808080; padding-left: 1.5rem; margin-bottom: 1.5rem;">
            <li>✅ GPT-4o-mini + DeepSeek-V3</li>
            <li>✅ Dual memory system</li>
            <li>✅ Google Docs storage</li>
        </ul>
    """, unsafe_allow_html=True)
    if st.button("Deploy AI Agent", key="aiagent", help="Workflow ID: QJZLBn9L6NbmjmLK"):
        st.success("✅ AI Agent workflow deployed!")
        st.balloons()

st.markdown("</div>", unsafe_allow_html=True)

# PRICING SECTION
st.markdown("""
<div class="section-padding" style="background: #111111;">
    <h2 style="color: #ffffff !important;">Simple Pricing</h2>
""", unsafe_allow_html=True)

col_p1, col_p2, col_p3 = st.columns(3)

with col_p1:
    st.markdown("""
    <div class="clean-card" style="text-align: center;">
        <h3>Starter</h3>
        <h1 style="color: #4a90e2; font-size: 2.5rem;">$20<span style="font-size: 1.2rem;">/mo</span></h1>
        <ul style="color: #808080; text-align: left; padding-left: 0;">
            <li>• 50 workflows/mo</li>
            <li>• 5K tasks</li>
            <li>• 10 integrations</li>
        </ul>
    """, unsafe_allow_html=True)
    if st.button("Get Started", key="starter"):
        st.success("Starter plan activated!")

with col_p2:
    st.markdown("""
    <div class="clean-card" style="text-align: center; position: relative;">
        <div style="position: absolute; top: -10px; left: 50%; transform: translateX(-50%);
                    background: #4a90e2; color: white; padding: 4px 16px; 
                    border-radius: 20px; font-size: 0.8rem;">MOST POPULAR</div>
        <h3>Pro</h3>
        <h1 style="color: #4a90e2; font-size: 2.5rem;">$35<span style="font-size: 1.2rem;">/mo</span></h1>
        <ul style="color: #808080; text-align: left; padding-left: 0;">
            <li>• 250 workflows/mo</li>
            <li>• 25K tasks</li>
            <li>• Priority support</li>
            <li>• Analytics</li>
        </ul>
    """, unsafe_allow_html=True)
    if st.button("Get Pro", key="pro"):
        st.success("Pro plan activated!")

with col_p3:
    st.markdown("""
    <div class="clean-card" style="text-align: center;">
        <h3>Business</h3>
        <h1 style="color: #4a90e2; font-size: 2.5rem;">$50<span style="font-size: 1.2rem;">/mo</span></h1>
        <ul style="color: #808080; text-align: left; padding-left: 0;">
            <li>• 500 workflows/mo</li>
            <li>• 50K tasks</li>
            <li>• Unlimited integrations</li>
            <li>• Team features</li>
        </ul>
    """, unsafe_allow_html=True)
    if st.button("Get Business", key="business"):
        st.success("Business plan activated!")

st.markdown("</div>", unsafe_allow_html=True)

# FINAL CTA
st.markdown("""
<div class="section-padding" style="text-align: center; background: #1a1a1a; border-radius: 16px;">
    <h2>Ready to automate?</h2>
    <p style="color: #a0a0a0; font-size: 1.2rem; margin-bottom: 2.5rem;">
        Deploy your first AI workflow in 30 seconds
    </p>
""", unsafe_allow_html=True)

if st.button("🚀 Start Free Trial (No Card)", key="final_trial"):
    st.balloons()
    st.success("Welcome to FlowMind AI! Trial activated!")

st.markdown("""
    <p style="color: #808080; margin-top: 2rem;">
        © 2026 FlowMind AI • Production AI workflows
    </p>
</div>
""", unsafe_allow_html=True)

