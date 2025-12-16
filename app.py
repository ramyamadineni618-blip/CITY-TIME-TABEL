import streamlit as st
from gemini_client import generate_ai_response
from college_context import build_college_prompt

# Page configuration
st.set_page_config(
    page_title="College AI Assistant",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 College AI Assistant")
st.caption("Ask anything about your college")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display previous messages
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Type your question here...")

if user_input:
    # Show user message
    st.session_state.chat_history.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # Build prompt with college context
    prompt = build_college_prompt(user_input)

    # Generate AI response
    try:
        ai_reply = generate_ai_response(prompt)
    except Exception as e:
        ai_reply = f"⚠️ Error: {str(e)}"

    # Show AI message
    st.session_state.chat_history.append(
        {"role": "assistant", "content": ai_reply}
    )
    with st.chat_message("assistant"):
        st.markdown(ai_reply)
