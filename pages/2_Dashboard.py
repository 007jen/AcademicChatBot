import streamlit as st
import json

st.set_page_config(page_title="Analytics Dashboard", page_icon="📊", layout="wide")

st.title("📊 Chatbot Analytics Dashboard")
st.markdown("Monitor student queries and bot performance here.")

def load_logs():
    try:
        with open("chat_logs.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

logs = load_logs()

if not logs:
    st.info("No chat logs available yet. Start chatting to generate data!")
else:
    total_queries = len(logs)
    
    intent_counts = {}
    for log in logs:
        intent = log.get("intent_detected", "Unknown")
        intent_counts[intent] = intent_counts.get(intent, 0) + 1
        
    top_intent = max(intent_counts, key=intent_counts.get) if intent_counts else "N/A"
    out_of_scope = intent_counts.get("Out of Scope", 0)
    
    # Key Metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Queries", total_queries)
    col2.metric("Most Common Topic", top_intent)
    col3.metric("Out of Scope Queries", out_of_scope)
    
    st.divider()
    
    # Chart
    st.subheader("Intent Distribution")
    st.bar_chart(intent_counts)
    
    st.divider()
    
    # Raw Data
    st.subheader("Recent Chat History")
    # Display last 10 logs reversed (newest first)
    for log in reversed(logs[-10:]):
        with st.expander(f"{log.get('timestamp')} - {log.get('intent_detected')}"):
            st.write(f"**Student:** {log.get('user_query')}")
            st.write(f"**Bot:** {log.get('bot_response')}")