"""ISC Chatbot - web interface version (ISC Club, Software department).

Same chatbot as chatbot_complete.py, but with a chat window instead of the terminal.
Run:  streamlit run app.py
"""
import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()  # reads the .env file

API_URL = "https://api.groq.com/openai/v1/chat/completions"
API_KEY = os.environ.get("GROQ_API_KEY")
MODEL = "openai/gpt-oss-120b"
LOGO = "isc_logo.png"

# Step 1: the personality (system message)
SYSTEM_PROMPT = (
    "You are a friendly AI assistant of the ISC club. "
    "Answer questions clearly and simply. Be polite, helpful, and encouraging."
)


# Step 2: one API call (exactly the same function as in chatbot_complete.py)
def ask_llm(history, temperature):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    body = {"model": MODEL, "messages": history, "temperature": temperature}
    response = requests.post(API_URL, headers=headers, json=body, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"]


# ---------- Page look (ISC colors) ----------
st.set_page_config(page_title="ISC Chatbot", page_icon=LOGO)
st.markdown("""
<style>
[data-testid="stSidebar"] {background-color: #0B1B4A;}
[data-testid="stSidebar"] * {color: #FFFFFF;}
[data-testid="stSidebar"] button {background-color: #2F7BF5; border: none;}
h1 {color: #0B1B4A;}
.blue {color: #2F7BF5;}
.badge {background:#F1ECFE; color:#4B2DB8; padding:3px 10px; border-radius:999px;
        font-size:13px; font-family:monospace;}
[data-testid="stSidebar"] textarea {background-color: #14245A; color: #FFFFFF;
        -webkit-text-fill-color: #FFFFFF;}
[data-testid="stToolbar"], [data-testid="stAppDeployButton"], #MainMenu {display: none;}
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.image(LOGO, width=160)
    st.markdown("### ISC bot")
    st.caption("Intelligent Systems Club")
    new_chat = st.button("➕ New chat", use_container_width=True)
    st.divider()
    # Step 1 from the interface: edit the system message here
    personality = st.text_area("Personality (system message)", SYSTEM_PROMPT, height=130,
                               help="Change it (pirate, math teacher, coach...) then press Ctrl+Enter")
    st.caption("Tip: click New chat to start fresh with the new personality.")
    temperature = st.slider("Creativity (temperature)", 0.0, 1.0, 0.7, 0.1)
    st.caption("0 = precise · 1 = creative")

# ---------- Header ----------
st.markdown('<h1>Build Your First <span class="blue">Chatbot</span></h1>', unsafe_allow_html=True)
st.markdown(f'<span class="badge">{MODEL} · Groq</span>', unsafe_allow_html=True)

if not API_KEY:
    st.error("GROQ_API_KEY not found. Create a .env file with: GROQ_API_KEY=gsk_...")
    st.stop()

# Step 4: the memory (kept between messages in session_state)
if "messages" not in st.session_state or new_chat:
    st.session_state.messages = [{"role": "system", "content": personality}]
    st.session_state.temps = {}   # temperature used for each bot answer (only for display)
st.session_state.messages[0]["content"] = personality   # always use the latest personality

# Show the conversation (we hide the system message)
for i, msg in enumerate(st.session_state.messages):
    if msg["role"] == "system":
        continue
    avatar = LOGO if msg["role"] == "assistant" else "👤"
    with st.chat_message(msg["role"], avatar=avatar):
        st.write(msg["content"])
        if i in st.session_state.temps:
            st.caption(f"🌡️ temperature {st.session_state.temps[i]}")

# Step 3: the "loop" -> Streamlit re-runs this file each time you send a message
user_input = st.chat_input("Ask the ISC bot anything")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})       # 4a
    with st.chat_message("user", avatar="👤"):
        st.write(user_input)

    with st.chat_message("assistant", avatar=LOGO):
        with st.spinner("ISC bot is thinking..."):
            try:
                answer = ask_llm(st.session_state.messages, temperature)            # 4b
            except requests.exceptions.HTTPError as e:
                st.session_state.messages.pop()
                st.error(f"API error: {e}")
                st.stop()
        st.write(answer)
        st.caption(f"🌡️ temperature {temperature}")
    st.session_state.messages.append({"role": "assistant", "content": answer})      # 4c
    st.session_state.temps[len(st.session_state.messages) - 1] = temperature
