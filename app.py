import streamlit as st
import pandas as pd
import google.generativeai as genai

# -------------------------------
# 1. API KEY INPUT PAGE
# -------------------------------
st.set_page_config(page_title="Gemini CSV Chatbot", page_icon="🤖")

# Session storage for API key
if "api_key" not in st.session_state:
    st.session_state.api_key = None

# If no API key yet → show API key input box
if not st.session_state.api_key:
    st.title("🔐 Enter Your Gemini API Key")
    st.markdown("To use this app, please enter your **Gemini API Key** below.")

    user_key = st.text_input("Gemini API Key", type="password")

    if st.button("Submit Key"):
        if user_key.strip() == "":
            st.error("API key cannot be empty!")
        else:
            st.session_state.api_key = user_key
            genai.configure(api_key=st.session_state.api_key)
            st.success("API key saved! You can now use the chatbot.")
            st.rerun()

    st.stop()   # IMPORTANT → stop here until key is entered


# -------------------------------------------------------------
# 2. MAIN APP (only loads if API key exists in session_state)
# -------------------------------------------------------------
st.title("🤖 Gemini CSV Chatbot")
st.markdown("Chat with your CSV using **Gemini 2.5 Flash**!")

# Initialize model
model = genai.GenerativeModel("models/gemini-2.5-flash")

# Session state for chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Upload CSV
uploaded_file = st.file_uploader("Upload CSV", type=["csv", "xlsx"])

df = None
csv_text = ""

if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.write("Preview of your data:")
    st.dataframe(df.head())

    csv_text = df.to_csv(index=False)

    st.divider()

    # Chat UI
    st.subheader("💬 Chat with your CSV")

    # Display chat history
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    # User input
    prompt = st.chat_input("Ask anything about the CSV data...")

    if prompt:
        st.session_state.chat_history.append({"role": "user", "content": prompt})

        message = f"""
You are a data analysis assistant. Use the uploaded CSV to answer queries.

CSV Data:
{csv_text}

User Question:
{prompt}

Respond clearly and concisely.
"""

        # Model response
        chat = model.start_chat()
        response = chat.send_message(message)
        answer = response.text

        st.session_state.chat_history.append({"role": "assistant", "content": answer})

        with st.chat_message("assistant"):
            st.write(answer)
