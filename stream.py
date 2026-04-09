import streamlit as st
from bot_core import get_chatbot_response
from database import log_interaction

st.set_page_config(page_title="Academic Support Bot", page_icon="🎓")

st.title("🎓 Academic Support Chatbot")
st.markdown("Ask me anything about the syllabus, exams, deadlines, or general college rules!")

# Initialize chat history in session state so it doesn't disappear on refresh
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Ask a question here..."):
    
    # 1. Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    
    # 2. Add user message to session chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 3. Get bot response using our Gemini Bot Core
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            bot_reply = get_chatbot_response(prompt)
            
            # Extract JSON components
            answer = bot_reply.get("answer", "I encountered a technical error.")
            intent = bot_reply.get("intent", "Unknown")
            
            st.markdown(answer)
            
    # 4. Add assistant response to session chat history
    st.session_state.messages.append({"role": "assistant", "content": answer, "intent": intent})
    
    # 5. Log the interaction to our JSON database to satisfy the deliverables
    log_interaction(prompt, intent, answer)