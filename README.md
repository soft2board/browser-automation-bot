# Browser Automation Bot

A Playwright-based browser automation framework for login automation, file downloads, form filling, and custom browser workflows.

## Features

- **Login Automation** — auto-fill credentials, submit, detect success
- **File Download** — click and save downloaded files
- **Form Filling** — type, select, upload files
- **Screenshots** — capture page or element screenshots
- **Video Recording** — record browser sessions
- **Stealth Mode** — headless or visible browser
- **Configurable** — viewport, proxy, timeouts
- **Modular Scenarios** — add new scenarios easily

## Quick Start

```bash
pip install -r requirements.txt
playwright install chromium
```

## Usage

### Login Automation

```bash
python main.py login \
  --url https://example.com/login \
  --username myuser \
  --password mypass \
  --screenshot output/screenshots/after_login.png
```

### File Download

```bash
python main.py download \
  --url https://example.com/download \
  --download-selector "a.download-link" \
  --output-dir output/downloads
```

### Custom Navigation

```bash
python main.py custom --url https://example.com --name homepage
```

### Show Browser Window

```bash
python main.py custom --url https://example.com --no-headless
```

## Commands

| Command | Description |
|---------|-------------|
| `login` | Automate login with credentials |
| `download` | Download a file from a page |
| `custom` | Navigate and take screenshot |

## Add a New Scenario

1. Create `scenarios/my_scenario.py`
2. Implement a class with `async def run(self, actions, ...)`
3. Add a subcommand in `main.py`

```python
class MyScenario:
    def __init__(self, actions):
        self.actions = actions

    async def run(self, url: str):
        await self.actions.page.goto(url)
        await self.actions.click(".my-button")
        return await self.actions.screenshot("result.png")
```

## Project Structure

```
browser-automation-bot/
├── bot/
│   ├── browser.py         # Playwright browser manager
│   ├── actions.py         # Click, type, wait, download
│   └── recorder.py        # Video recording
├── scenarios/
│   ├── login.py           # Login automation
│   └── download.py        # File download
├── output/
│   ├── screenshots/
│   └── videos/
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

## Configuration via Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `BOT_HEADLESS` | true | Run browser headless |
| `BOT_SLOW_MO` | 0 | Slow down actions (ms) |
| `BOT_TIMEOUT` | 30000 | Default timeout (ms) |
| `BOT_VIEWPORT_WIDTH` | 1280 | Browser window width |
| `BOT_VIEWPORT_HEIGHT` | 720 | Browser window height |
| `BOT_RECORD_VIDEO` | false | Record video of session |

## Use Cases

- Automated login for testing
- Form filling / data entry automation
- File download from web apps
- Website monitoring with screenshots
- RPA (Robotic Process Automation) tasks
