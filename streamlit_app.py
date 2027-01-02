
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load local environment variables
load_dotenv()

# Get API key from local .env or Streamlit Cloud secrets
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        api_key = None

# Page configuration
st.set_page_config(
    page_title="Karthik's Gemini Chatbot",
    page_icon="🤖"
)

st.title("🤖 Karthik's Gemini Chatbot")
st.caption("Powered by Google Gemini API")

if not api_key:
    st.error("Gemini API key not found. Please configure your API key.")
    st.stop()

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "previous_interaction_id" not in st.session_state:
    st.session_state.previous_interaction_id = None

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Type your message here...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Gemini is thinking..."):
            try:
                request_args = {
                    "model": "gemini-3.5-flash-lite",
                    "input": prompt
                }

                if st.session_state.previous_interaction_id:
                    request_args["previous_interaction_id"] = (
                        st.session_state.previous_interaction_id
                    )

                response = client.interactions.create(**request_args)
                answer = response.output_text

                st.markdown(answer)

                st.session_state.previous_interaction_id = response.id

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
