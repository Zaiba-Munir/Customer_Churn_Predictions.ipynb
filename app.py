import streamlit as st
import google.generativeai as genai

# Page Setup
st.set_page_config(page_title="🏠 AI House Price Advisor", page_icon="🏠")
st.title("🏠 AI House Price Advisor")
st.markdown("**Ask me anything about house prices & real estate!**")

# API Key
genai.configure(api_key="AIzaSyBnwgVdCk_e15w9jynkC7GKzyRgJEtLv-E")

model = genai.GenerativeModel(
    model_name='gemini-2.0-flash',
    system_instruction="""You are an expert real estate advisor. 
    You help users with:
    1. House price estimates
    2. Factors affecting property values  
    3. Buying and selling tips
    4. Neighborhood comparisons
    5. Real estate market trends
    Always give helpful, practical advice in simple language."""
)

# Chat History
if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat(history=[])
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User Input
user_input = st.chat_input("Ask about house prices...")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = st.session_state.chat.send_message(user_input)
            reply = response.text
            st.write(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})