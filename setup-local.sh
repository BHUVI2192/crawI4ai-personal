#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
# Only normal Chromium is needed for the local crawler, not stealth-mode Patchright.
python -m playwright install chromium
crawl4ai-doctor
printf '\nSetup complete. Try: .venv/bin/python personal/privacy_crawler.py https://www.mozilla.org --max-pages 6\n'
