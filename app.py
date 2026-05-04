import streamlit as st
import google.generativeai as genai

# Configure page
st.set_page_config(
    page_title="Gemini Chatbot",
    page_icon="🤖"
)

# API key from Streamlit secrets
genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

# Load model
model = genai.GenerativeModel("gemini-2.5-flash")

# Title
st.title("🤖 Gemini AI Chatbot")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
prompt = st.chat_input("Type your message...")

if prompt:

    # Show user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    # AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):
            response = model.generate_content(prompt)
            ai_response = response.text

            st.write(ai_response)

            st.session_state.messages.append({
                "role": "assistant",
                "content": ai_response
            })