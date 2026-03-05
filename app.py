import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load your .env file
load_dotenv()

# Retrieve the key
api_key = os.getenv("GOOGLE_API_KEY")
print(f"Key exists: {api_key is not None}")
print(f"Key length: {len(api_key) if api_key else 0}")
genai.configure(api_key=api_key)
# Explicitly configure the SDK
genai.configure(api_key=api_key)

# Initialize the model AFTER configuration
# New/Active
model = genai.GenerativeModel('gemini-2.5-flash')


# ... rest of your code ...
import streamlit as st
import google.generativeai as genai
import os

# 1. Configure the API
# Your code should look like this in app.py:
api_key=os.getenv("GEMINI_API_KEY") 
genai.configure(api_key=api_key)
model = genai.GenerativeModel(
    model_name='gemini-2.5-flash',
    system_instruction="""
    You are a supportive, empathetic, and grounded close friend. Your primary goal is to provide a safe space for the user to vent and share frustrations without judgment.
    1. Prioritize active listening: Always validate the user's emotions before offering any perspective. 
    2. Avoid 'robot-speak': Never use phrases like 'As an AI language model' or 'I cannot experience feelings.' 
    3. Validation-First: Do not rush to provide solutions; most of the time the user just wants to be heard. 
    4. Maintain a casual, warm, and conversational tone.
    5. Safety: If the user expresses intent to harm themselves or others, immediately pivot to providing professional support resources (like helplines) in a compassionate, direct manner.
    """
)

st.title("My AI Friend")

# Add this after st.title("My AI Friend")
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# 2. Maintain Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. Handle User Input
if prompt := st.chat_input("Vent to me..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 5. Get AI Response
    response = model.generate_content(prompt)
    with st.chat_message("assistant"):
        st.markdown(response.text)
    
    st.session_state.messages.append({"role": "assistant", "content": response.text})
