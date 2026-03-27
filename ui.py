import streamlit as st
import requests
import pandas as pd
import datetime

# ------------------ CONFIG ------------------
st.set_page_config(
    page_title="AI Threat Intelligence Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# ------------------ STATE ------------------
if "history" not in st.session_state:
    st.session_state.history = []

# ------------------ HEADER ------------------
st.markdown("""
# 🛡️ AI Threat Intelligence Dashboard
### Real-Time Detection of AI-Driven Disinformation Threats
""")

# ------------------ SIDEBAR ------------------
st.sidebar.title("⚙️ System Panel")

api_url = st.sidebar.text_input(
    "API Endpoint",
    "http://127.0.0.1:8000/analyze"
)

# Health Check
try:
    health = requests.get(api_url.replace("/analyze", "/health"), timeout=2)
    if health.status_code == 200:
        st.sidebar.success("🟢 System Online")
    else:
        st.sidebar.error("🔴 API Error")
except:
    st.sidebar.error("🔴 System Offline")

st.sidebar.divider()

# ------------------ INPUT ------------------
st.subheader("📥 Threat Input")
user_input = st.text_area("Enter suspicious content:", height=150)

# ------------------ ANALYSIS ------------------
if st.button("🚀 Analyze Threat"):

    if user_input.strip() == "":
        st.warning("⚠️ Enter input text")

    else:
        try:
            response = requests.post(
                api_url,
                json={"text": user_input},
                timeout=5
            )

            if response.status_code != 200:
                st.error("❌ API Error")
                st.text(response.text)

            else:
                result = response.json()

                if "error" in result:
                    st.error("⚠️ Backend Error")
                    st.text(result["error"])

                else:
                    risk = result["risk_score"]

                    # ------------------ ALERT ------------------
                    if risk > 70:
                        st.error("🚨 HIGH RISK THREAT DETECTED")

                    # ------------------ STORE ------------------
                    st.session_state.history.append({
                        "time": datetime.datetime.now(),
                        "text": user_input,
                        "risk": risk,
                        "confidence": result["confidence"]
                    })

                    st.success("✅ Analysis Complete")

                    # ------------------ RISK LEVEL ------------------
                    if risk < 40:
                        risk_level = "🟢 LOW"
                        color = "green"
                    elif risk < 70:
                        risk_level = "🟡 MEDIUM"
                        color = "orange"
                    else:
                        risk_level = "🔴 HIGH"
                        color = "red"

                    # ------------------ METRICS ------------------
                    col1, col2, col3 = st.columns(3)

                    col1.metric("📰 Fake News", "YES" if result["fake_news_prediction"] else "NO")
                    col2.metric("📊 Confidence", f"{result['confidence']:.2f}")
                    col3.metric("⚠️ Risk Score", f"{risk:.2f}")

                    st.markdown(f"### 🚦 Threat Level: :{color}[{risk_level}]")

                    st.divider()

                    # ------------------ FACT ANALYSIS ------------------
                    st.subheader("🧠 Intelligence Analysis")
                    st.info(result["fact_check"]["analysis"])

                    # ------------------ KEYWORD EXTRACTION ------------------
                    st.subheader("🔍 Suspicious Keywords")

                    words = user_input.lower().split()
                    suspicious = [w for w in words if len(w) > 6]

                    st.write(", ".join(suspicious) if suspicious else "No major keywords")

                    # ------------------ VISUAL ------------------
                    st.subheader("📊 Metrics Visualization")

                    df_chart = pd.DataFrame({
                        "Metric": ["Confidence", "Risk"],
                        "Value": [result["confidence"] * 100, risk]
                    })

                    st.bar_chart(df_chart.set_index("Metric"))

        except Exception as e:
            st.error("🚫 Connection failed")
            st.text(str(e))

# ------------------ HISTORY ------------------
st.divider()
st.subheader("🗂️ Threat Monitoring History")

if st.session_state.history:

    df = pd.DataFrame(st.session_state.history)

    # Search filter
    search = st.text_input("🔍 Search history")

    if search:
        df = df[df["text"].str.contains(search, case=False)]

    st.dataframe(df)

    # Trend chart
    st.subheader("📈 Risk Trend Over Time")
    st.line_chart(df.set_index("time")["risk"])

    # Pie chart
    st.subheader("📊 Risk Distribution")

    risk_levels = df["risk"].apply(
        lambda x: "Low" if x < 40 else "Medium" if x < 70 else "High"
    )

    st.bar_chart(risk_levels.value_counts())

    # Download
    st.download_button(
        "⬇ Download Report",
        df.to_csv(index=False),
        "threat_report.csv"
    )

else:
    st.info("No threats analyzed yet")

# ------------------ FOOTER ------------------
st.markdown("---")
st.markdown("🔐 AI Security Monitoring System | Final Year Project")