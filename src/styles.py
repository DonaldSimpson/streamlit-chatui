"""CSS injection and branding helpers — inspired by the Streamly aesthetic."""

from __future__ import annotations

import base64

from src.config import APP_NAME, SIDEBAR_TAGLINE

# ── Sidebar avatar SVG ────────────────────────────────────────────────────────
# Circular badge with a layered "data / stacked bars" icon in the accent colour.
# Encoded to base64 so it renders as an <img> and accepts CSS class styling.
_AVATAR_SVG = """\
<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
  <circle cx="120" cy="120" r="120" fill="#0d1117"/>
  <rect x="68" y="85"  width="104" height="16" rx="8" fill="#00A3FF"/>
  <rect x="74" y="112" width="74"  height="16" rx="8" fill="#00A3FF" opacity="0.55"/>
  <rect x="80" y="139" width="42"  height="16" rx="8" fill="#00A3FF" opacity="0.25"/>
</svg>"""


def _avatar_data_uri() -> str:
    encoded = base64.b64encode(_AVATAR_SVG.encode()).decode()
    return f"data:image/svg+xml;base64,{encoded}"


def avatar_widget() -> None:
    """Render the glowing circular avatar into the current Streamlit container."""
    import streamlit as st

    uri = _avatar_data_uri()
    tagline_html = (
        f'<p style="margin:6px 0 0;font-size:0.65rem;color:#484f58;'
        f'letter-spacing:0.08em;text-transform:uppercase;">{SIDEBAR_TAGLINE}</p>'
        if SIDEBAR_TAGLINE
        else ""
    )
    st.markdown(
        f'<div style="text-align:center;padding-bottom:0.5rem;">'
        f'<img src="{uri}" class="cover-glow" '
        f'style="width:72%;max-width:160px;border-radius:50%;">'
        f'<p style="margin:10px 0 2px;font-size:0.9rem;font-weight:700;'
        f'color:#c9d1d9;letter-spacing:0.02em;">{APP_NAME}</p>'
        f"{tagline_html}"
        f"</div>",
        unsafe_allow_html=True,
    )


# ── CSS ───────────────────────────────────────────────────────────────────────
CSS = """
<style>
    /* ── App chrome ───────────────────────────────────────────────────── */
    #MainMenu  {visibility: hidden;}
    footer     {visibility: hidden;}
    header     {visibility: hidden;}

    /* ── Glow effect (Streamly-style, azure-tuned) ────────────────────── */
    .cover-glow {
        padding:  3px;
        position: relative;
        z-index:  -1;
        box-shadow:
            0 0  5px #001833,
            0 0 10px #003066,
            0 0 15px #004d99,
            0 0 20px #0066cc,
            0 0 25px #0080ff,
            0 0 30px #00a3ff,
            0 0 40px #66c3ff;
    }

    /* ── Background ───────────────────────────────────────────────────── */
    [data-testid="stAppViewContainer"] {
        background: #0e1117;
    }

    /* ── Layout ───────────────────────────────────────────────────────── */
    .main .block-container {
        padding-top:    1.5rem;
        padding-bottom: 0;
        max-width:      800px;
    }

    /* ── Sidebar ──────────────────────────────────────────────────────── */
    [data-testid="stSidebar"] {
        background:   #0e1117;
        border-right: 1px solid #1a1f2e;
    }
    [data-testid="stSidebarContent"] {
        padding: 1.5rem 1rem 1rem;
    }

    /* Sidebar markdown section headings */
    [data-testid="stSidebar"] .stMarkdown h3 {
        font-size:      0.63rem  !important;
        font-weight:    700      !important;
        letter-spacing: 0.1em   !important;
        text-transform: uppercase !important;
        color:          #484f58  !important;
        margin:         1rem 0 0.4rem !important;
    }

    /* Sidebar field labels */
    [data-testid="stSidebar"] label {
        font-size:      0.7rem  !important;
        font-weight:    600     !important;
        letter-spacing: 0.07em !important;
        text-transform: uppercase !important;
        color:          #6e7681 !important;
    }

    /* ── Text / password inputs ───────────────────────────────────────── */
    input[type="text"],
    input[type="password"] {
        background:    #0d1117  !important;
        border:        1px solid #21262d !important;
        border-radius: 7px      !important;
        color:         #c9d1d9  !important;
        font-size:     0.82rem  !important;
        transition:    border-color 0.15s ease, box-shadow 0.15s ease !important;
    }
    input[type="text"]:focus,
    input[type="password"]:focus {
        border-color: #00a3ff                      !important;
        box-shadow:   0 0 0 3px rgba(0,163,255,0.09) !important;
    }
    input:disabled { opacity: 0.4 !important; }

    /* ── Buttons ──────────────────────────────────────────────────────── */
    [data-testid="stButton"] > button {
        border-radius:  7px      !important;
        font-size:      0.72rem  !important;
        font-weight:    600      !important;
        letter-spacing: 0.06em  !important;
        text-transform: uppercase !important;
        border:         1px solid #21262d !important;
        background:     transparent !important;
        color:          #6e7681  !important;
        transition:     all 0.15s ease !important;
        padding:        0.35rem 0.75rem !important;
    }
    [data-testid="stButton"] > button:hover {
        border-color: rgba(0,163,255,0.4)   !important;
        color:        #00a3ff               !important;
        background:   rgba(0,163,255,0.05) !important;
    }

    /* ── Chat messages ────────────────────────────────────────────────── */
    div[data-testid="stChatMessage"] {
        border-radius: 10px;
        border:        1px solid #161b22;
        padding:       0.75rem 1rem;
        margin-bottom: 0.35rem;
        background:    #0d1117;
    }

    /* User messages */
    div[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
        background:   #0e1728;
        border-color: rgba(0,163,255,0.14);
    }

    /* Message body */
    div[data-testid="stChatMessage"] p,
    div[data-testid="stChatMessage"] li {
        font-size:   0.9rem;
        line-height: 1.65;
        color:       #c9d1d9;
    }

    /* Tables in messages */
    div[data-testid="stChatMessage"] th {
        background:     #161b22 !important;
        color:          #8b949e !important;
        font-size:      0.72rem !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    div[data-testid="stChatMessage"] td {
        border-color: #21262d !important;
    }

    /* Inline code */
    div[data-testid="stChatMessage"] code {
        background:    #161b22 !important;
        border:        1px solid #21262d !important;
        border-radius: 4px    !important;
        padding:       0.1em 0.38em !important;
        font-size:     0.82em !important;
        color:         #79c0ff !important;
    }

    /* Code blocks */
    div[data-testid="stChatMessage"] pre {
        background:    #0d1117 !important;
        border:        1px solid #21262d !important;
        border-radius: 8px    !important;
    }

    /* ── Chat input ───────────────────────────────────────────────────── */
    [data-testid="stBottom"] {
        background:  linear-gradient(0deg, #0e1117 72%, transparent) !important;
        padding-top: 1.5rem !important;
    }
    [data-testid="stChatInput"] textarea {
        background:    #0d1117 !important;
        border:        1px solid #21262d !important;
        border-radius: 10px   !important;
        color:         #c9d1d9 !important;
        font-size:     0.88rem !important;
        line-height:   1.55   !important;
        padding:       0.7rem 1rem !important;
        resize:        none   !important;
        transition:    border-color 0.15s ease, box-shadow 0.15s ease !important;
    }
    [data-testid="stChatInput"] textarea:focus {
        border-color: #00a3ff                      !important;
        box-shadow:   0 0 0 3px rgba(0,163,255,0.08) !important;
        outline:      none !important;
    }
    [data-testid="stChatInput"] textarea::placeholder {
        color: #3d444d !important;
    }

    /* ── Dividers ─────────────────────────────────────────────────────── */
    hr { border-color: #1a1f2e !important; margin: 0.75rem 0 !important; }

    /* ── Captions ─────────────────────────────────────────────────────── */
    [data-testid="stCaptionContainer"] p {
        font-size:      0.7rem  !important;
        color:          #484f58 !important;
        letter-spacing: 0.01em !important;
    }

    /* ── Scrollbar ────────────────────────────────────────────────────── */
    * { scrollbar-width: thin; scrollbar-color: #21262d transparent; }
    *::-webkit-scrollbar           { width: 4px; height: 4px; }
    *::-webkit-scrollbar-track     { background: transparent; }
    *::-webkit-scrollbar-thumb     { background: #21262d; border-radius: 4px; }
    *::-webkit-scrollbar-thumb:hover { background: #30363d; }
</style>
"""


def inject() -> None:
    import streamlit as st

    st.markdown(CSS, unsafe_allow_html=True)
