# crawl4ai-personal

A local-first web crawling and privacy-policy research workspace powered by the open-source [Crawl4AI](crawl4ai/) engine (`0.9.6`). Everything runs on your own machine with headless Chromium—no cloud API keys or paid credits required.

## What's Inside

- **`personal/privacy_crawler.py`** — CLI tool that discovers a website's privacy policy/notice pages, extracts clean Markdown, and flags key topic evidence into a timestamped `results/` directory.
- **`personal/test_privacy_crawler.py`** — Unit tests for URL normalization, link discovery, and policy detection.
- **`deploy/docker/server.py`** — Local FastAPI server with an interactive web **Playground UI** (`/playground/`) and REST API (`/crawl`, `/docs`).
- **`setup-local.sh`** — One-command setup script for creating `.venv`, installing dependencies, and setting up Playwright Chromium.
- **`crawl4ai/`** — Core Apache-2.0 Crawl4AI library.

---

## Setup

Requires Python 3.12+ (`python3-venv` on Debian/Ubuntu/Linux Mint):

```bash
bash setup-local.sh
```

This creates `.venv`, installs `Crawl4AI` in editable mode, downloads Chromium for Playwright, and runs `crawl4ai-doctor` to verify browser crawling works.

If Playwright reports missing system libraries on Linux:

```bash
sudo .venv/bin/python -m playwright install-deps chromium
.venv/bin/crawl4ai-doctor
```

---

## 1. Privacy Policy Crawler (CLI)

Point the script at a website homepage or a direct privacy notice URL:

```bash
.venv/bin/python personal/privacy_crawler.py https://www.mozilla.org
```

Or target a single page directly:

```bash
.venv/bin/python personal/privacy_crawler.py https://www.mozilla.org/en-US/privacy/ --max-pages 1
```

### How It Works

1. **Crawls the starting URL** in headless Chromium while respecting `robots.txt`.
2. **Discovers candidate links** on the same host (prioritizing privacy-related link labels and common paths such as `/privacy-policy`, `/privacy`, `/legal/privacy`, `/privacy.html`). External policy links are recorded without being followed.
3. **Filters likely policies** by checking for substantial content (≥ 100 words), a privacy-related title/heading, and matches across at least 3 of 8 topics (`data collection`, `cookies and tracking`, `data sharing`, `retention`, `user rights`, `children`, `transfers`, `contact`).
4. **Saves structured output** under `results/<domain>-<timestamp>/`:
   - `policy-N.md` — Extracted Markdown of each matched document
   - `report.json` — Source URLs, crawl failures, external links, and keyword-matched evidence snippets

### Options

| Flag | Default | Description |
| :--- | :--- | :--- |
| `--max-pages` | `8` | Maximum pages to crawl (`1`–`30`) |
| `--delay` | `1.0` | Delay in seconds between requests (`0.5`–`60`) |
| `--output` | `results` | Base directory for crawl output |
| `--model` | `None` | Optional local [Ollama](https://ollama.com/) model name for summarization |

### Optional Local AI Summary (Ollama)

If Ollama is running locally on `127.0.0.1:11434` with a model pulled:

```bash
.venv/bin/python personal/privacy_crawler.py https://www.mozilla.org --model qwen2.5:7b
```

This sends up to 14,000 characters of each matched policy to your local Ollama instance and saves `policy-N-analysis.md`.

---

## 2. Local Web Playground UI

To run the interactive browser playground locally, install the server dependencies once:

```bash
.venv/bin/pip install -r deploy/docker/requirements.txt
```

Start the server:

```bash
cd deploy/docker
CRAWL4AI_ARTIFACT_DIR=/tmp/crawl4ai_outputs ../../.venv/bin/python server.py
```

Then open **http://127.0.0.1:11235/playground/** in your browser.

> **Authentication note:** If `CRAWL4AI_API_TOKEN` is not set in your environment, `server.py` generates an ephemeral token at startup and prints it in the terminal (`CRAWL4AI_API_TOKEN=...`). Paste that token into the **API token** field in the top-right corner of the Playground before clicking **Run**.

---

## Running Tests

```bash
python3 -m unittest discover -s personal -p 'test_*.py'
```

---

## Attribution & Disclaimer

- Built on the upstream Apache-2.0 Crawl4AI codebase (`0.9.6`, commit recorded in `UPSTREAM_COMMIT.txt`). See `LICENSE` for license details.
- `personal/privacy_crawler.py` uses heuristic link discovery and keyword matching for personal research; it is not a legal compliance audit or a tracker/cookie scanner. Only crawl public sites you are permitted to access.
