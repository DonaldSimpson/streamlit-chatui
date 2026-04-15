"""HTTP bridge to the Fargate (or other) API backing streamlit-chatui."""

from __future__ import annotations

import os
from typing import Any, Optional

import requests

DEFAULT_TIMEOUT_S = 3.0


def get_api_base() -> Optional[str]:
    base = os.environ.get("STREAMLIT_CHATUI_API_BASE") or os.environ.get("FARGATE_BASE_URL")
    if base:
        return base.rstrip("/")
    return None


def health_url(base: str) -> str:
    return f"{base}/health"


def check_health(base: str, timeout_s: float = DEFAULT_TIMEOUT_S) -> tuple[bool, str]:
    try:
        response = requests.get(health_url(base), timeout=timeout_s)
        ok = 200 <= response.status_code < 300
        snippet = (response.text or "").strip().replace("\n", " ")[:160]
        detail = f"HTTP {response.status_code}"
        if snippet:
            detail = f"{detail} — {snippet}"
        return ok, detail
    except requests.RequestException as exc:
        return False, str(exc)


def post_json(
    path: str,
    token: str,
    payload: Optional[dict[str, Any]] = None,
    *,
    timeout_s: float = DEFAULT_TIMEOUT_S,
) -> requests.Response:
    base = get_api_base()
    if not base:
        raise RuntimeError("API base URL is not configured (set STREAMLIT_CHATUI_API_BASE).")

    url = f"{base}/{path.lstrip('/')}"
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    return requests.post(url, headers=headers, json=payload or {}, timeout=timeout_s)
