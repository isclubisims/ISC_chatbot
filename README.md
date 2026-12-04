# ISC Chatbot – web interface version

The same chatbot we built in the workshop (`chatbot_complete.py`), but with a real chat window
in your browser instead of the terminal.

```
ISC Chatbot/
├── app.py            the chatbot + the interface
├── isc_logo.png      the ISC logo
├── requirements.txt  the libraries to install
├── .env.example      example of the key file
└── README.md         this file
```

## 1. Open the folder

In VS Code: **File → Open Folder** → select `ISC Chatbot`, then open a terminal: **Terminal → New Terminal**.

## 2. Install the libraries (only once)

```powershell
python -m pip install -r requirements.txt
```

This installs `requests` (HTTP calls), `python-dotenv` (reads the `.env` file) and `streamlit` (the interface).

## 3. Add your Groq key (only once)

Create a file named **`.env`** in this folder (copy `.env.example`) and put your key inside:

```
GROQ_API_KEY=gsk_paste_your_key_here
```

No quotes, no spaces. Get a free key at https://console.groq.com → API Keys.
Never share this file or upload it to GitHub.

## 4. Start the chatbot

```powershell
python -m streamlit run app.py
```

Your browser opens at **http://localhost:8501**. Type a message at the bottom and press Enter.

To stop it: go back to the terminal and press **Ctrl + C**.

## What is where in `app.py`

| Workshop step | In the interface | In the code |
|---|---|---|
| 1 Personality | Editable "Personality" box + creativity slider in the sidebar | `SYSTEM_PROMPT` (default), `personality`, `temperature` |
| 2 One API call | Model badge under the title | `ask_llm()` (same as in the terminal version) |
| 3 The loop | The message box at the bottom | `st.chat_input(...)` – Streamlit re-runs the file at each message |
| 4 Memory | The whole conversation on screen | `st.session_state.messages` + `append` |

**New chat** clears the memory (keeps only the personality).

Try it: in the **Personality** box, write `You are a pirate. Always talk like a pirate.`,
press **Ctrl + Enter**, then click **New chat** and say hello.

## If something goes wrong

| Problem | Fix |
|---|---|
| `'streamlit' is not recognized` | Use `python -m streamlit run app.py` (not just `streamlit`) |
| `No module named ...` | Run step 2 again |
| Red box "GROQ_API_KEY not found" | The `.env` file is missing, misnamed (`.env.txt`?) or not in this folder |
| `API error: 401` | Wrong key – copy it again from the Groq console |
| `API error: 429` | Too many requests – wait a few seconds |
| `'python' is not recognized` | Try `py` instead of `python` |
