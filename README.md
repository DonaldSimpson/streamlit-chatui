# streamlit-chatui

A clean, configurable chat interface built with [Streamlit](https://streamlit.io) — styled for a professional, enterprise feel out of the box. Drop in your own backend to make it fully functional.

![Demo App screenshot](assets/Screenshot.png)

---

## Features

- **One-file configuration** — rename the app, change branding, toggle sidebar fields, and set the welcome message all from `src/config.py`
- **Enterprise-styled dark theme** — azure-glow sidebar avatar, custom CSS, premium chat bubble styling
- **Mock replies that actually answer questions** — the default assistant can explain how to configure, authenticate, and wire a real backend before you've written a line of your own code
- **Service health indicator** — sidebar shows a live green/red status dot for your backend once configured
- **Bearer token input** — session-only, never written to disk; ready to forward to any authenticated API
- **Getting Started guide** — [`docs/getting-started.md`](docs/getting-started.md) covers every common task

---

## Quick Start

```bash
git clone https://github.com/DonaldSimpson/streamlit-chatui
cd streamlit-chatui
pip install -r requirements.txt
streamlit run app.py
```

The app runs immediately with mock replies — no API key or backend required.

---

## Configuration

Everything is set in **`src/config.py`**:

```python
APP_NAME          = "Demo App"       # Browser tab, sidebar logo, welcome message
APP_SHORT_NAME    = "Demo"           # Chat input placeholder
PLATFORM_NAME     = "AppName"        # Service/platform label in the sidebar
SIDEBAR_TAGLINE   = ""               # Optional subtitle under the logo
ASSISTANT_WELCOME = "Welcome to …"   # Opening message in the chat
SHOW_TOKEN_INPUT  = True             # Show/hide bearer token field
```

Save the file — the running app updates immediately.

For the full configuration reference, wiring a real backend, and service health setup, see the **[Getting Started guide](docs/getting-started.md)**.

---

## Connecting a Real Backend

Replace `mock_assistant_reply` in `src/chat_mock.py` with a call to your API:

```python
def mock_assistant_reply(user_message: str) -> str:
    headers = {"Authorization": f"Bearer {st.session_state.auth_token}"}
    r = requests.post(
        os.environ["STREAMLIT_CHATUI_API_BASE"] + "/chat",
        json={"message": user_message},
        headers=headers,
    )
    return r.json()["reply"]
```

Works with any HTTP API — FastAPI, AWS Fargate, OpenAI, Anthropic, Bedrock, etc.

---

## Project Structure

```
streamlit-chatui/
├── app.py                  # Entry point
├── src/
│   ├── config.py           # ← All branding and feature flags
│   ├── chat_mock.py        # Mock replies — replace with your API call
│   ├── api_client.py       # Health check and HTTP helpers
│   └── styles.py           # CSS, theme, and sidebar avatar
├── docs/
│   └── getting-started.md  # Full setup and customisation guide
└── .streamlit/
    └── config.toml         # Streamlit theme colours
```

---

## Environment Variables

| Variable | Purpose |
|---|---|
| `STREAMLIT_CHATUI_API_BASE` | Base URL of your backend (e.g. `https://your-service.example.com`). Health checks poll `{base}/health`. |

---

## License

MIT
