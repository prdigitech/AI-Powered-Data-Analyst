🤖 Gemini CSV Chatbot

Chat with your CSV or Excel files using Google Gemini 2.5 Flash, Python, and Streamlit.

This app allows users to upload spreadsheet data, ask questions, and get AI-powered insights in a conversational chat interface.

📦 Installation & Setup
🐧 If You Are Using Windows — Install WSL First

To run this project inside a Linux environment on Windows:

Open PowerShell as Administrator

Run:

wsl --install


Restart your system

Open Ubuntu from Start Menu

Navigate to your project folder (e.g. /mnt/d/...)

This gives you a full Linux environment for Python, Streamlit, and venv.

1️⃣ Clone the repository
git clone <your-repo-url>
cd <repo-folder>

2️⃣ Create a virtual environment
python3 -m venv venv


Activate it:

Linux / macOS (WSL included):

source venv/bin/activate


Windows CMD/PowerShell:

venv\Scripts\activate

3️⃣ Install dependencies

Make sure requirements.txt exists, then run:

pip install -r requirements.txt

🔑 Getting Your Gemini API Key

You must generate a Gemini API key before using the chatbot.

Steps:

Visit 👉 https://aistudio.google.com

Sign in with your Google account

Go to API Keys

Click Create API Key

Select Create API Key in Google AI Studio

Copy your API key

🧠 How the App Handles Your API Key

The app asks you to enter your API key when you start it

The key is stored temporarily in streamlit.session_state

It is NOT saved, NOT written to disk, and NOT uploaded anywhere

You stay fully in control

🚀 Running the Application

After installing dependencies:

streamlit run app.py


The app will open in your browser at:

http://localhost:8501

📁 Features

Upload CSV or Excel files

Live data preview

Chat interface powered by Gemini 2.5 Flash

Ask natural language questions about your data

Multi-turn chat with memory

No backend required

🛠 Technologies Used

Python

Streamlit

Pandas

Google Generative AI (Gemini 2.5 Flash)

dotenv (optional)

📝 Notes

This is a demo/testing application, not a production deployment

API usage costs depend on Gemini model pricing

Your API key is never logged or stored