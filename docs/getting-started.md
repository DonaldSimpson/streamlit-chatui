# Getting Started

A quick reference for the most common customisations and wiring tasks.

---

## Configuration

Everything visible in the UI is driven by **`src/config.py`**. Edit that one file and the running app picks up the changes automatically on save.

```python
APP_NAME        = "Your Product Name"   # Browser tab, sidebar logo, welcome message
APP_SHORT_NAME  = "YourProd"            # Chat input placeholder
PLATFORM_NAME   = "Acme API"           # Service/platform label in the sidebar
SIDEBAR_TAGLINE = "Powered by Acme"    # Optional subtitle under the logo (blank = hidden)
ASSISTANT_WELCOME = "Hi, I'm …"        # Opening message shown in the chat
CHAT_PLACEHOLDER  = "Ask Acme…"        # Input box placeholder text
SHOW_TOKEN_INPUT  = True               # Show/hide the bearer token field
SHOW_SESSION_ID   = False              # Show/hide the session ID field (dev use)
```

---

## Authentication

The bearer token entered in the sidebar is stored in **Streamlit session state** only — it is never written to disk, never logged, and is cleared when the browser tab closes.

To read it anywhere in the app:

```python
token = st.session_state.auth_token
```

To forward it to a backend service:

```python
headers = {"Authorization": f"Bearer {st.session_state.auth_token}"}
response = requests.post(your_endpoint, json=payload, headers=headers)
```

---

## Connecting a Backend

Replace `mock_assistant_reply` in **`src/chat_mock.py`** with a call to your real API:

```python
import os, requests, streamlit as st

def mock_assistant_reply(user_message: str) -> str:
    token   = st.session_state.auth_token
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"message": user_message}

    r = requests.post(
        os.environ["STREAMLIT_CHATUI_API_BASE"] + "/chat",
        json=payload,
        headers=headers,
    )
    return r.json()["reply"]
```

This pattern works for any HTTP API — a FastAPI service, AWS Fargate, or a direct call to an LLM provider SDK (OpenAI, Anthropic, Bedrock, etc.).

Set `STREAMLIT_CHATUI_API_BASE` in your environment before running:

```bash
export STREAMLIT_CHATUI_API_BASE=https://your-service.example.com
streamlit run app.py
```

---

## Service Health

The sidebar health indicator polls **`{STREAMLIT_CHATUI_API_BASE}/health`** once per minute and shows a green or red dot.

Without `STREAMLIT_CHATUI_API_BASE` set, it shows **not configured** — this is expected in local development.

The check lives in **`src/api_client.py`**. Adjust the `/health` path there if your endpoint differs.

---

## Running Locally

```bash
git clone https://github.com/DonaldSimpson/streamlit-chatui
cd streamlit-chatui
pip install -r requirements.txt
streamlit run app.py
```

---

## Project Structure

```
streamlit-chatui/
├── app.py                  # Main entry point
├── src/
│   ├── config.py           # ← All branding and feature flags live here
│   ├── chat_mock.py        # Replace mock_assistant_reply() with your API call
│   ├── api_client.py       # Health check and HTTP helpers
│   └── styles.py           # CSS injection and sidebar avatar
├── docs/
│   └── getting-started.md  # This file
└── .streamlit/
    └── config.toml         # Theme colours
```
