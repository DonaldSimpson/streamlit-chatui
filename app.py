"""Main entry point — see src/config.py to configure branding and behaviour."""

from __future__ import annotations

import uuid

import streamlit as st

from src import api_client, chat_mock, styles
from src.config import (
    APP_NAME,
    CHAT_PLACEHOLDER,
    PLATFORM_NAME,
    SHOW_SESSION_ID,
    SHOW_TOKEN_INPUT,
)


def _init_session_state() -> None:
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())
    st.session_state.setdefault("auth_token", "")
    if "messages" not in st.session_state:
        st.session_state.messages = chat_mock.seed_messages()


def _health_indicator() -> None:
    base = api_client.get_api_base()
    if not base:
        st.caption("Service: not configured")
        return

    ok, detail = _cached_health(base)
    color = "#3fb950" if ok else "#f85149"
    label = "Reachable" if ok else "Unreachable"
    st.markdown(
        f"<p style='margin:0;display:flex;align-items:center;gap:8px;'>"
        f"<span style='display:inline-block;width:8px;height:8px;border-radius:50%;"
        f"background:{color};box-shadow:0 0 6px {color}66;'></span>"
        f"<span style='color:#8b949e;font-size:0.8rem;font-weight:500;'>{label}</span></p>",
        unsafe_allow_html=True,
    )
    st.caption(detail)


@st.cache_data(ttl=60, show_spinner=False)
def _cached_health(base: str) -> tuple[bool, str]:
    return api_client.check_health(base)


def _render_chat() -> None:
    # Render history from session state (previous turns).
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # New input: render immediately in this pass AND store for future reruns.
    # Appending to session_state and waiting for a rerun causes a one-turn lag
    # where the first message appears only after the second is submitted.
    if prompt := st.chat_input(CHAT_PLACEHOLDER):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        reply = chat_mock.mock_assistant_reply(prompt)
        st.session_state.messages.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)


def main() -> None:
    st.set_page_config(
        page_title=APP_NAME,
        layout="wide",
        initial_sidebar_state="expanded",
    )
    styles.inject()
    _init_session_state()

    with st.sidebar:
        styles.avatar_widget()

        if SHOW_TOKEN_INPUT:
            st.markdown("### Auth")
            token = st.text_input(
                f"{PLATFORM_NAME} token",
                value=st.session_state.auth_token,
                type="password",
                placeholder="Paste bearer token…",
                help="Stored in session state only — never written to disk.",
            )
            st.session_state.auth_token = token

        if SHOW_SESSION_ID:
            st.markdown("### Session")
            st.text_input(
                "Session ID",
                value=st.session_state.session_id,
                disabled=True,
            )

        st.markdown("### Service")
        _health_indicator()

        st.divider()

        if st.button("Clear conversation", use_container_width=True):
            st.session_state.messages = chat_mock.seed_messages()
            st.rerun()

        st.markdown(
            """
            <a href="https://github.com/DonaldSimpson/streamlit-chatui"
               target="_blank"
               style="display:flex;align-items:center;gap:7px;margin-top:auto;
                      padding-top:1.5rem;text-decoration:none;
                      color:#484f58;font-size:0.72rem;transition:color 0.15s ease;"
               onmouseover="this.style.color='#8b949e'"
               onmouseout="this.style.color='#484f58'">
              <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14"
                   viewBox="0 0 16 16" fill="currentColor" style="flex-shrink:0;">
                <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38
                         0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13
                         -.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66
                         .07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15
                         -.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0
                         1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82
                         1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01
                         1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/>
              </svg>
              DonaldSimpson/streamlit-chatui
            </a>
            """,
            unsafe_allow_html=True,
        )

    _render_chat()


if __name__ == "__main__":
    main()
