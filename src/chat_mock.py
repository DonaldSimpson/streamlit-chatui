"""Mock assistant replies — swap mock_assistant_reply() for a real backend call."""

from __future__ import annotations

import re

from src.config import APP_NAME, ASSISTANT_WELCOME, DOCS_URL, PLATFORM_NAME

_GUIDE = DOCS_URL  # shorthand used in replies below


def seed_messages() -> list[dict[str, str]]:
    """Opening thread shown on first load — gives the screen immediate substance."""
    return [
        {"role": "assistant", "content": ASSISTANT_WELCOME},
        {"role": "user",      "content": "What can you help me with?"},
        {
            "role": "assistant",
            "content": (
                f"Here's what I can do in this build:\n\n"
                f"| Topic | Try asking… |\n"
                f"| --- | --- |\n"
                f"| **Configuration** | *How do I rename the app?* |\n"
                f"| **Auth** | *How is the bearer token stored?* |\n"
                f"| **Backend** | *How do I connect a real API?* |\n"
                f"| **Service** | *Is the backend reachable?* |\n\n"
                f"For full setup instructions see the [Getting Started guide]({_GUIDE})."
            ),
        },
    ]


def _contains_any(text: str, words: tuple[str, ...]) -> bool:
    return any(w in text for w in words)


def mock_assistant_reply(user_message: str) -> str:
    """Return a canned reply (no network). Replace with your real API call."""
    t = user_message.strip().lower()
    if not t:
        return "I didn't receive any text — please try again."

    if _contains_any(t, ("hello", "hi", "hey", "howdy")):
        return f"Hello! I'm the **{APP_NAME}** assistant. What can I help you with?"

    if _contains_any(t, ("help", "what can you", "capabilities", "what do you do")):
        return (
            f"Here's what I can do in this build:\n\n"
            f"| Topic | Try asking… |\n"
            f"| --- | --- |\n"
            f"| **Configuration** | *How do I rename the app?* |\n"
            f"| **Auth** | *How is the bearer token stored?* |\n"
            f"| **Backend** | *How do I connect a real API?* |\n"
            f"| **Service** | *Is the backend reachable?* |\n\n"
            f"For full setup instructions see the [Getting Started guide]({_GUIDE})."
        )

    # ── Configuration ────────────────────────────────────────────────────────
    if _contains_any(t, ("rename", "app name", "config", "configure", "customis", "customiz",
                         "branding", "platform name", "setup", "change the name")):
        return (
            f"Edit **`src/config.py`** — that's the only file you need to touch. "
            f"Set `APP_NAME`, `PLATFORM_NAME`, and any other labels there and the app updates on save.\n\n"
            f"→ [Configuration reference]({_GUIDE}#configuration)"
        )

    # ── Auth / token ─────────────────────────────────────────────────────────
    if _contains_any(t, ("token", "bearer", "auth", "authenticat", "stored", "session",
                         "secret", "credential", "password")):
        return (
            f"The bearer token is held in **Streamlit session state** only — "
            f"never written to disk, cleared when the tab closes. "
            f"It's available anywhere in the app as `st.session_state.auth_token`.\n\n"
            f"→ [Authentication guide]({_GUIDE}#authentication)"
        )

    # ── Backend / API connection ──────────────────────────────────────────────
    if _contains_any(t, ("backend", "api", "connect", "integrat", "real model", "real llm",
                         "wire", "endpoint", "fargate", "bedrock", "openai", "anthropic",
                         "replace", "swap")):
        return (
            f"Replace `mock_assistant_reply` in **`src/chat_mock.py`** with a call to your API. "
            f"The bearer token and base URL are both ready to use — no other files need changing.\n\n"
            f"→ [Connecting a backend]({_GUIDE}#connecting-a-backend)"
        )

    # ── Service health ────────────────────────────────────────────────────────
    if _contains_any(t, ("health", "service", "status", "reachable", "ping", "backend up",
                         "is it running", "configured", "not configured")):
        return (
            f"Set the `STREAMLIT_CHATUI_API_BASE` environment variable to your service URL "
            f"and the sidebar indicator will poll `{{base}}/health` every 60 seconds. "
            f"Without it, **not configured** is shown — that's expected locally.\n\n"
            f"→ [Service health]({_GUIDE}#service-health)"
        )

    # ── Generic fallback ─────────────────────────────────────────────────────
    snippet = user_message.strip()
    if len(snippet) > 200:
        snippet = snippet[:200] + "…"
    return (
        f"I don't have a specific answer for that in this demo build.\n\n"
        f"Try asking about **configuration**, **auth**, **connecting a backend**, or **service health** — "
        f"or see the [Getting Started guide]({_GUIDE}) for the full picture."
    )
