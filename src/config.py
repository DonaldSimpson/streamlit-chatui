"""Central application configuration — edit here, changes propagate everywhere."""

# ── Branding ─────────────────────────────────────────────────────────────────
APP_NAME: str = "Demo App"
APP_SHORT_NAME: str = "Demo"          # Used in compact contexts (tab title, placeholder)
PLATFORM_NAME: str = "AppName"        # Replaces product/platform name throughout UI

# ── Sidebar ───────────────────────────────────────────────────────────────────
SIDEBAR_TAGLINE: str = ""             # Optional one-liner shown under the logo (leave blank to hide)
SHOW_TOKEN_INPUT: bool = True         # Show bearer token field
SHOW_SESSION_ID: bool = False         # Show session ID field (useful for debugging)

# ── Docs ─────────────────────────────────────────────────────────────────────
DOCS_URL: str = "https://github.com/DonaldSimpson/streamlit-chatui/blob/main/docs/getting-started.md"

# ── Chat ──────────────────────────────────────────────────────────────────────
ASSISTANT_WELCOME: str = (
    f"Welcome to **{APP_NAME}**. How can I help you today?"
)
CHAT_PLACEHOLDER: str = f"Message {APP_SHORT_NAME}…"
