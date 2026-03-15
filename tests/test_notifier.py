"""Tests for pushover_notifier.notifier."""

from unittest.mock import patch, MagicMock

import pytest

from pushover_notifier.notifier import notify


@pytest.fixture(autouse=True)
def _clear_env(monkeypatch):
    """Ensure env vars don't leak between tests."""
    monkeypatch.delenv("PUSHOVER_API_TOKEN", raising=False)
    monkeypatch.delenv("PUSHOVER_USER_KEY", raising=False)


class TestNotify:
    """Tests for the notify() function."""

    def test_successful_notification(self):
        """notify() returns success when the API responds 200."""
        mock_resp = MagicMock()
        mock_resp.json.return_value = {"status": 1, "request": "abc123"}
        mock_resp.raise_for_status.return_value = None

        with patch("pushover_notifier.notifier.requests.post", return_value=mock_resp) as mock_post:
            result = notify(
                "Build done",
                api_token="fake-token",
                user_key="fake-user",
            )

        assert result["success"] is True
        assert result["response"]["status"] == 1

        # Verify the correct payload was sent
        call_kwargs = mock_post.call_args
        assert call_kwargs[1]["data"]["message"] == "Build done"
        assert call_kwargs[1]["data"]["title"] == "Copilot Task Finished"

    def test_custom_title_and_priority(self):
        """notify() passes custom title and priority to the API."""
        mock_resp = MagicMock()
        mock_resp.json.return_value = {"status": 1}
        mock_resp.raise_for_status.return_value = None

        with patch("pushover_notifier.notifier.requests.post", return_value=mock_resp) as mock_post:
            notify(
                "Done!",
                title="Custom Title",
                priority=1,
                api_token="t",
                user_key="u",
            )

        payload = mock_post.call_args[1]["data"]
        assert payload["title"] == "Custom Title"
        assert payload["priority"] == 1

    def test_missing_api_token_raises(self):
        """notify() raises ValueError when no API token is available."""
        with pytest.raises(ValueError, match="API token"):
            notify("test", user_key="u")

    def test_missing_user_key_raises(self):
        """notify() raises ValueError when no user key is available."""
        with pytest.raises(ValueError, match="user key"):
            notify("test", api_token="t")

    def test_network_error_returns_failure(self):
        """notify() returns success=False on network errors."""
        import requests as req

        with patch(
            "pushover_notifier.notifier.requests.post",
            side_effect=req.ConnectionError("no network"),
        ):
            result = notify("test", api_token="t", user_key="u")

        assert result["success"] is False
        assert "no network" in result["response"]

    def test_reads_credentials_from_env(self, monkeypatch):
        """notify() falls back to environment variables for credentials."""
        monkeypatch.setenv("PUSHOVER_API_TOKEN", "env-token")
        monkeypatch.setenv("PUSHOVER_USER_KEY", "env-user")

        mock_resp = MagicMock()
        mock_resp.json.return_value = {"status": 1}
        mock_resp.raise_for_status.return_value = None

        with patch("pushover_notifier.notifier.requests.post", return_value=mock_resp) as mock_post:
            result = notify("from env")

        assert result["success"] is True
        payload = mock_post.call_args[1]["data"]
        assert payload["token"] == "env-token"
        assert payload["user"] == "env-user"
