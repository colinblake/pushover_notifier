"""Send push notifications via the Pushover API."""

import os
from pathlib import Path
from typing import Optional

import requests
from dotenv import load_dotenv

# Load .env from the project root (two levels up from this file)
_PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(_PROJECT_ROOT / ".env")

PUSHOVER_API_URL = "https://api.pushover.net/1/messages.json"


def notify(
    message: str,
    title: str = "Copilot Task Finished",
    priority: int = 0,
    api_token: Optional[str] = None,
    user_key: Optional[str] = None,
) -> dict:
    """Send a push notification via Pushover.

    Args:
        message: The notification body text.
        title: Notification title. Defaults to "Copilot Task Finished".
        priority: Pushover priority (-2 to 2). 0 is normal.
        api_token: Pushover API token. Falls back to PUSHOVER_API_TOKEN env var.
        user_key: Pushover user key. Falls back to PUSHOVER_USER_KEY env var.

    Returns:
        dict with keys 'success' (bool) and 'response' (API JSON or error string).

    Raises:
        ValueError: If API token or user key is missing.
    """
    token = api_token or os.getenv("PUSHOVER_API_TOKEN")
    user = user_key or os.getenv("PUSHOVER_USER_KEY")

    if not token:
        raise ValueError(
            "Pushover API token is required. Set PUSHOVER_API_TOKEN in .env "
            "or pass api_token argument."
        )
    if not user:
        raise ValueError(
            "Pushover user key is required. Set PUSHOVER_USER_KEY in .env "
            "or pass user_key argument."
        )

    payload = {
        "token": token,
        "user": user,
        "message": message,
        "title": title,
        "priority": priority,
    }

    try:
        resp = requests.post(PUSHOVER_API_URL, data=payload, timeout=10)
        resp.raise_for_status()
        return {"success": True, "response": resp.json()}
    except requests.RequestException as exc:
        return {"success": False, "response": str(exc)}
