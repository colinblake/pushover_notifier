# Pushover Notifier

Push notifications for task completion via [Pushover](https://pushover.net/).

## Setup

### 1. Create the conda environment

```bash
conda create -n pushover_notifier python=3.12
conda activate pushover_notifier
pip install -e ".[dev]"
```

### 2. Configure credentials

Create a `.env` file in the project root (already gitignored):

```
PUSHOVER_API_TOKEN=your_api_token
PUSHOVER_USER_KEY=your_user_key
```

## Usage

```python
from pushover_notifier import notify

# Basic notification
result = notify("Training complete!")

# Custom title and priority
result = notify("Build failed!", title="CI Alert", priority=1)

# Returns: {"success": True, "response": {...}}
```

### Parameters

| Parameter   | Type | Default                    | Description                        |
|-------------|------|----------------------------|------------------------------------|
| `message`   | str  | *(required)*               | Notification body text             |
| `title`     | str  | `"Copilot Task Finished"`  | Notification title                 |
| `priority`  | int  | `0`                        | Pushover priority (-2 to 2)        |
| `api_token` | str  | from `.env`                | Override Pushover API token        |
| `user_key`  | str  | from `.env`                | Override Pushover user key         |

## Testing

```bash
conda activate pushover_notifier
pytest tests/ -v
```

## Project Structure

```
pushover_notifier/
├── pushover_notifier/
│   ├── __init__.py       # Package exports
│   └── notifier.py       # Core notify() function
├── tests/
│   └── test_notifier.py  # pytest tests
├── .env                  # Pushover credentials (gitignored)
├── .gitignore
├── pyproject.toml        # Package config & dependencies
└── README.md
```
