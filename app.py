import streamlit as st
import pandas as pd
import plotly.express as px
import time
import random

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Responsibly.AI",
    page_icon="🛡️",
    layout="wide"
)

# --- SIDEBAR NAVIGATION ---
st.sidebar.title("🛡️ RESPONSIBLY.AI")
st.sidebar.caption("The Responsible AI Training & Monitoring Platform")

menu = st.sidebar.radio(
    "Navigation",
    ["Executive Dashboard", "Training Dojo", "Live Monitoring", "About"]
)

# --- MOCK DATA GENERATION ---
def get_mock_risk_data():
    dates = pd.date_range(start="2024-01-01", periods=30)
    # Simulating risk going down as training goes up
    risk_scores = [max(10, 85 - (i * 2) + random.randint(-5, 5)) for i in range(30)]
    return pd.DataFrame({"Date": dates, "Risk Score": risk_scores})

# --- PAGE: EXECUTIVE DASHBOARD ---
if menu == "Executive Dashboard":
    st.title("Executive Dashboard")
    st.markdown("### The 'Digital Guardian' View")
    st.write("Answering the question: *'Can I trust my team?'*")

    # Key Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Current Risk Score", "12/100", "-5%")
    col2.metric("IP Leaks Prevented", "142", "+12 this week")
    col3.metric("Team Compliance", "94%", "+2%")
    col4.metric("Active Licenses", "1,250", "Enterprise Tier")

    st.divider()

    # Risk Analysis Chart
    col_chart, col_insight = st.columns([2, 1])
    
    with col_chart:
        st.subheader("Organizational Risk Trend")
        df = get_mock_risk_data()
        fig = px.line(df, x="Date", y="Risk Score", title="Risk Reduction Post-Implementation")
        fig.update_traces(line_color='#00CC96', line_width=4)
        st.plotly_chart(fig, use_container_width=True)

    with col_insight:
        st.subheader("Insights")
        st.info("Risk dropped by **70%** since introducing 'Gamified Levels'.")
        st.warning("Department 'Engineering' has the highest frequency of AI usage.")
        st.success("ROI: Estimated **$450k** saved in potential IP litigation costs.")

# --- PAGE: TRAINING DOJO ---
elif menu == "Training Dojo":
    st.title("🎓 Interactive Learning Dojo")
    st.write("Replacing passive video courses with active decision making.")
    
    # Progress Bar
    st.write("Your Certification Progress:")
    st.progress(65)
    
    st.divider()

    st.subheader("Level 3: The 'Black Box' Scenario")
    st.write("Scenario: You are working on the 'Elmenus' codebase. You are stuck on a sorting algorithm. To save time, you consider using ChatGPT.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.code("""
// PRIVATE COMPANY CODE
void sortOrders(vector<Order>& orders) {
    // complex proprietary logic...
}
        """, language="cpp")

    with col2:
        st.markdown("**Action: What do you do?**")
        
        choice = st.radio("Select your prompt strategy:", 
                 ("Paste the whole function to fix errors.",
                  "Paste only the error message, no code.",
                  "Obfuscate variable names, then paste code.",
                  "Write a generic version of the problem without proprietary logic."))
        
        if st.button("Submit Decision"):
            if choice == "Write a generic version of the problem without proprietary logic.":
                st.balloons()
                st.success("✅ CORRECT! You sanitized the context. No IP was leaked.")
            elif choice == "Paste the whole function to fix errors.":
                st.error("❌ CRITICAL FAIL. You just leaked proprietary logic to a public LLM.")
                st.caption("This incident has been logged.")
            else:
                st.warning("⚠️ RISKY. While better than pasting everything, metadata can still be inferred.")

# --- PAGE: LIVE MONITORING ---
elif menu == "Live Monitoring":
    st.title("👁️ Real-Time Monitoring")
    st.caption("Simulating the Chrome Extension & API Interceptors")

    st.markdown("### Live Event Log")
    
    # Simulating a live feed of events
    events = [
        {"time": "10:42:01", "user": "Alex (Junior Dev)", "action": "Blocked: PII Detected (SSN)", "severity": "High"},
        {"time": "10:41:45", "user": "Sarah (Marketing)", "action": "Allowed: GenAI Text Draft", "severity": "Low"},
        {"time": "10:40:12", "user": "Mike (Sales)", "action": "Warning: Competitor Data", "severity": "Medium"},
    ]

    for event in events:
        if event['severity'] == "High":
            st.error(f"🔴 {event['time']} | {event['user']} | {event['action']}")
        elif event['severity'] == "Medium":
            st.warning(f"tj🟡 {event['time']} | {event['user']} | {event['action']}")
        else:
            st.success(f"🟢 {event['time']} | {event['user']} | {event['action']}")

    st.divider()
    
    st.subheader("Configuration")
    st.toggle("Block Code Pasting", value=True)
    st.toggle("Block PII (Social Security, Credit Cards)", value=True)
    st.toggle("Allow OpenAI", value=True)
    st.toggle("Allow Anthropic", value=False)

# --- PAGE: ABOUT ---
elif menu == "About":
    st.title("About Responsibly.AI")
    
    col1, col2 = st.columns(2)
    with col1:
        st.image("https://placehold.co/600x400?text=Responsibly.AI+Pitch+Deck", caption="Pitch Deck Overview")
    
    with col2:
        st.subheader("Market Opportunity")
        st.markdown("""
        * **TAM:** $380B
        * **SAM:** $10.5B
        """)
        
        st.subheader("Business Model")
        st.markdown("""
        1.  **Enterprise License:** Per-seat SaaS
        2.  **Educational License:** Semester bulk pricing
        3.  **Certification API:** Verification fees
        """)
    
    st.info("Contact: contact@responsibly.ai")

# --- FOOTER ---
st.sidebar.markdown("---")
st.sidebar.markdown("© 2025 Responsibly.AI")
st.sidebar.write("v1.0.0 Prototype")