# Journal

## 2026-03-14 — Initial Setup

### Goal
Create a notification system that sends Pushover push notifications when a Copilot task finishes.

### What was done
- Initialized project with conda environment (`copilot_notifier`, Python 3.12)
- Built `copilot_notifier` package with a single `notify()` function
- Credentials stored in `.env`, loaded via `python-dotenv`
- Uses Pushover REST API via `requests`
- 6 pytest tests covering: success, custom params, missing credentials, network errors, env var fallback
- All tests passing
- Verified real notification delivery to Pushover

### Decisions
- Kept it as a simple importable function (no CLI entry point for now)
- Returns dict with `success` bool + `response` rather than raising on API errors — makes it easy to use in scripts without try/except
- `.env` is gitignored; credentials are never committed

### Next steps
- Could add a CLI entry point (`notify "message"`) if shell chaining is needed later
- Could add sound/device targeting via additional Pushover parameters
