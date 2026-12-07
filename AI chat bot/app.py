import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

st.title("AI Chatbot")
st.write("Welcome! I am your AI assistant.")

api_key=os.getenv("GEMINI_API_KEY")

client=genai.Client(api_key=api_key)
if "messages" not in st.session_state:
        st.session_state.messages=[]
user_input=st.chat_input("Enter your message here :")

if user_input:
    response=client.models.generate_content(model="gemini-2.5-flash",contents=user_input)
    if user_input:
        st.session_state.messages.append(
        {
            "role":"user",
            "content":user_input
        }
        )
    ai_response=response.text or "no response generated"
    st.session_state.messages.append(
    {
        "role":"assistent",
        "content":ai_response
    }
    )
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])
