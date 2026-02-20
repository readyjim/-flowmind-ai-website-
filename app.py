import streamlit as st

st.set_page_config(
    page_title="FlowMind AI ✨", 
    page_icon="🌟",
    layout="wide"
)

# GEN-Z BLUE AESTHETIC CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');
    
* { font-family: 'Poppins', sans-serif; }
.main { 
    background: linear-gradient(135deg, #1e3c72 0%, #2a5298 25%, #00d4ff 50%, #667eea 75%, #764ba2 100%) !important;
    color: white !important;
    padding: 0 !important;
}
h1 { 
    background: linear-gradient(45deg, #00d4ff, #667eea) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    font-size: 4.5rem !important; 
    font-weight: 800 !important;
    text-align: center;
    text-shadow: 0 0 40px rgba(0,212,255,0.6) !important;
}
h2 { 
    background: linear-gradient(45deg, #ff6b6b, #4ecdc4) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    font-size: 2.8rem !important;
    font-weight: 700 !important;
}
.glow-card {
    background: rgba(255,255,255,0.15) !important;
    backdrop-filter: blur(25px) !important;
    border: 2px solid rgba(255,255,255,0.2) !important;
    border-radius: 25px !important;
    padding: 2.5rem !important;
    margin: 1.5rem 0 !important;
    transition: all 0.5s cubic-bezier(0.68, -0.55, 0.265, 1.55) !important;
    box-shadow: 0 25px 50px rgba(0,0,0,0.3) !important;
}
.glow-card:hover {
    transform: translateY(-15px) scale(1.02) !important;
    border-color: #00d4ff !important;
    box-shadow: 0 35px 70px rgba(0,212,255,0.4) !important;
}
.cta-glow {
    background: linear-gradient(45deg, #ff6b6b, #4ecdc4, #00d4ff) !important;
    border: none !important;
    color: white !important;
    padding: 1.2rem 3.5rem !important;
    font-size: 1.3rem !important;
    font-weight: 700 !important;
    border-radius: 50px !important;
    box-shadow: 0 15px 35px rgba(255,107,107,0.4) !important;
    height: 70px !important;
    animation: rainbow-glow 3s ease-in-out infinite alternate !important;
}
@keyframes rainbow-glow {
    0% { box-shadow: 0 15px 35px rgba(255,107,107,0.6); }
    33% { box-shadow: 0 15px 35px rgba(78,205,196,0.6); }
    66% { box-shadow: 0 15px 35px rgba(0,212,255,0.6); }
    100% { box-shadow: 0 15px 35px rgba(102,126,234,0.6); }
}
.metric-kid {
    font-size: 4rem !important; 
    background: linear-gradient(45deg, #ff6b6b, #00d4ff) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    font-weight: 800 !important;
    text-shadow: 0 0 30px rgba(0,212,255,0.8) !important;
}
.emoji-burst {
    font-size: 3rem !important;
    animation: bounce 2s infinite !important;
}
@keyframes bounce {
    0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
    40% { transform: translateY(-20px); }
    60% { transform: translateY(-10px); }
}
</style>
""", unsafe_allow_html=True)

# 🎉 Kid-Friendly Hero Section
st.markdown("""
<div style='text-align: center; padding: 5rem 2rem 3rem;'>
    <h1>🌟 FlowMind AI Magic ✨</h1>
    <p style='font-size: 1.8rem; color: rgba(255,255,255,0.9); max-width: 700px; margin: 2rem auto; line-height: 1.6;'>
        <strong>Speak your dreams → AI makes it happen! 🎤</strong><br>
        No coding. Super easy. Works for EVERYONE! 👶✨
    </p>
    <div class='emoji-burst'>🚀🤖💫</div>
</div>
""", unsafe_allow_html=True)

# Animated Kid-Friendly Metrics
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class='glow-card' style='text-align: center;'>
        <div class='metric-kid'>15K+</div>
        <p style='font-size: 1.3rem; color: rgba(255,255,255,0.8);'>Happy Kids & Parents 🎉</p>
        <div style='font-size: 2rem;'>👨‍👩‍👧‍👦</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class='glow-card' style='text-align: center;'>
        <div class='metric-kid'>3K+</div>
        <p style='font-size: 1.3rem; color: rgba(255,255,255,0.8);'>Magic Workflows ✨</p>
        <div style='font-size: 2rem;'>⚡🎪</div>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class='glow-card' style='text-align: center;'>
        <div class='metric-kid'>5M!</div>
        <p style='font-size: 1.3rem; color: rgba(255,255,255,0.8);'>Minutes of Fun Saved 😄</p>
        <div style='font-size: 2rem;'>🎮⏰</div>
    </div>
    """, unsafe_allow_html=True)

# Super Fun CTA
st.markdown("""
<div style='text-align: center; padding: 4rem 2rem;'>
    <h2>🎠 Say Magic Words → Watch AI Work!</h2>
    <p style='font-size: 1.5rem; color: rgba(255,255,255,0.9); margin-bottom: 3rem;'>
        "Send birthday reminders to all friends" → <strong>POOF! ✨ AI does it!</strong>
    </p>
    """, unsafe_allow_html=True)

col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
with col_btn1:
    if st.button("🎮 Play Free Now!", key="play", help="Super easy! No cards needed!"):
        st.balloons()
        st.markdown("### 🎉 YAY! Welcome to Magic World! ✨")
with col_btn2:
    if st.button("👨‍👩‍👧 Show Mom/Dad", key="show"):
        st.success("✅ Shared with family! 📱")
with col_btn3:
    if st.button("🎥 Magic Demo", key="demo"):
        st.info("✨ Video coming soon!")

st.markdown("</div>", unsafe_allow_html=True)

# Playful Demo Section
st.markdown("""
<div style='padding: 4rem 2rem;'>
    <h2 style='text-align: center;'>🎪 Super Easy Examples</h2>
    <div style='display: flex; flex-wrap: wrap; gap: 2rem; justify-content: center;'>
""", unsafe_allow_html=True)

examples = [
    ("🎂 Birthday Reminders", "AI sends messages to all friends!"),
    ("📚 Homework Helper", "AI organizes your school tasks!"),
    ("🎮 Game Score Tracker", "AI remembers all your high scores!"),
    ("👨‍👩‍👧 Family Chat", "AI sends updates to mom & dad!"),
    ("🌟 Achievement Tracker", "AI celebrates all your wins!")
]

for i, (emoji, desc) in enumerate(examples):
    col_num = i % 3
    if col_num == 0:
        st.markdown("</div><div style='display: flex; flex-wrap: wrap; gap: 2rem; justify-content: center;'>", unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class='glow-card' style='width: 300px; text-align: center;'>
        <div style='font-size: 4rem; margin-bottom: 1rem;'>{emoji}</div>
        <h3>{desc}</h3>
        <button class='cta-glow' style='width: 100%; margin-top: 1rem;'>Try This! ✨</button>
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div></div>", unsafe_allow_html=True)

# Kid-Friendly Pricing
st.markdown("""
<div style='padding: 4rem 2rem; background: rgba(0,0,0,0.2);'>
    <h2 style='text-align: center;'>💎 Choose Your Magic Level</h2>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    <div class='glow-card'>
        <h3 style='text-align: center;'>🧒 Kid Starter</h3>
        <h1 style='text-align: center;'>FREE!</h1>
        <ul style='color: rgba(255,255,255,0.9); text-align: left;'>
            <li>🎮 10 magic workflows</li>
            <li>👨‍👩‍👧 Family sharing</li>
            <li>📱 Mobile fun</li>
            <li>✨ Basic AI magic</li>
        </ul>
        <div style='text-align: center; margin-top: 2rem;'>
            <button class='cta-glow'>Start FREE! 🎉</button>
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='glow-card'>
        <div style='background: linear-gradient(45deg, #ff6b6b, #4ecdc4); color: white; padding: 0.7rem 1.5rem; border-radius: 25px; display: inline-block; font-size: 1rem; margin-bottom: 1rem;'>⭐ SUPER POPULAR</div>
        <h3 style='text-align: center;'>🎮 Pro Gamer</h3>
        <h1 style='text-align: center;'>$9.99<span style='font-size: 1.5rem;'>/month</span></h1>
        <ul style='color: rgba(255,255,255,0.9); text-align: left;'>
            <li>⚡ Unlimited magic</li>
            <li>🤖 Super AI power</li>
            <li>🌐 All your games</li>
            <li>👑 VIP support</li>
            <li>🎁 Bonus features</li>
        </ul>
        <div style='text-align: center; margin-top: 2rem;'>
            <button class='cta-glow'>Get Pro Power! 🚀</button>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# Fun Footer
st.markdown("""
<div style='text-align: center; padding: 4rem 2rem; background: rgba(0,0,0,0.4); border-top: 2px solid rgba(255,255,255,0.2);'>
    <h2>🎉 Ready for Magic? ✨</h2>
    <div style='font-size: 3rem; margin: 2rem 0;'>🚀🤖🎮👨‍👩‍👧‍👦✨</div>
    <div style='margin: 2rem 0;'>
        <button class='cta-glow'>🎠 Start Playing FREE!</button>
    </div>
    <p style='color: rgba(255,255,255,0.7); font-size: 1.1rem;'>
        Made with ❤️ for kids & families | © 2026 FlowMind AI
    </p>
</div>
""", unsafe_allow_html=True)
