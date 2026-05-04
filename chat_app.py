import streamlit as st


st.set_page_config(
    page_title="ChatGPT-like App",
    page_icon="💬",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b, #334155);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 16px;
    margin-bottom: 30px;
}

.info-box {
    background: rgba(255, 255, 255, 0.08);
    padding: 15px;
    border-radius: 15px;
    border: 1px solid rgba(255, 255, 255, 0.15);
    margin-bottom: 20px;
    text-align: center;
    color: #e2e8f0;
}

.stButton button {
    width: 100%;
    border-radius: 12px;
    background-color: #ef4444;
    color: white;
    border: none;
    padding: 10px;
    font-weight: 600;
}

.stButton button:hover {
    background-color: #dc2626;
    color: white;
}
</style>
""", unsafe_allow_html=True)


st.markdown('<div class="main-title">💬 ChatGPT-like App</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Built with Python & Streamlit — No LLMs or APIs</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-box">
This is a simple mock chat assistant.  
All responses are generated locally using Python logic.
</div>
""", unsafe_allow_html=True)


def get_mock_response(user_message):
    message = user_message.lower()

    if any(word in message for word in ["hello", "hi", "hey"]):
        return "Hello! Nice to meet you 👋 How can I help you today?"

    elif "how are you" in message:
        return "I'm doing great! I am only a mock assistant, but I am ready to chat 😄"

    elif "streamlit" in message:
        return "Streamlit is a Python framework used to build interactive web applications easily."

    elif "python" in message:
        return "Python is a powerful programming language used in web development, data analysis, automation, and more."

    elif "api" in message or "llm" in message or "ai" in message:
        return "This app does not use any external API, LLM, or real AI model. The response is generated locally."

    elif "help" in message:
        return "You can ask me about Python, Streamlit, or how this mock chat app works."

    elif "name" in message:
        return "I am a local mock assistant built with Python and Streamlit."

    elif "bye" in message or "goodbye" in message:
        return "Goodbye! Thanks for trying the app 👋"

    else:
        return f"You said: '{user_message}'. This is a mock response generated locally without using any external AI."


if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I am a simple mock assistant. Ask me anything."
        }
    ]


if st.button("Clear Chat"):
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Chat cleared! How can I help you now?"
        }
    ]


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.write(user_input)

    assistant_response = get_mock_response(user_input)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_response
        }
    )

    with st.chat_message("assistant"):
        st.write(assistant_response)