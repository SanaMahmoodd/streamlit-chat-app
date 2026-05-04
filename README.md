# ChatGPT-like App with Streamlit

A simple ChatGPT-style chat application built using Python and Streamlit.

This project does not use any external LLM, AI model, or third-party API.  
All assistant responses are generated locally using a simple Python mock response function.

## Features

- ChatGPT-like user interface
- Built with Streamlit chat components
- Uses `st.chat_message`
- Uses `st.chat_input`
- Stores chat history using `st.session_state.messages`
- Local mock response logic
- Clear Chat button
- Simple and clean UI design
- No external APIs or LLMs used

## Technologies Used

- Python
- Streamlit
- Streamlit Chat Components
- Session State
- Functions
- Git
- GitHub

## Project Structure

streamlit-chat-app/
│
├── chat_app.py
├── requirements.txt
└── README.md

## How to Run Locally

1. Clone the repository:
git clone YOUR_REPOSITORY_LINK

2. Open the project folder:
cd streamlit-chat-app

3. Install the required package:
pip install -r requirements.txt

4. Run the application:
streamlit run chat_app.py

## How It Works

The app uses Streamlit’s built-in chat components to create a simple chat interface.

When the user types a message, it is stored in:
st.session_state.messages

This keeps the conversation history visible during the session.

The assistant response is generated using a local Python function:
get_mock_response(user_message)

This function checks the user input and returns a predefined mock response.

No real AI model, external LLM, or API is used.

## Demo Video

Demo video link:
PASTE_YOUR_YOUTUBE_OR_GOOGLE_DRIVE_LINK_HERE

## GitHub Repository

Repository link:
PASTE_YOUR_GITHUB_REPOSITORY_LINK_HERE

## Author

Sana Saleh