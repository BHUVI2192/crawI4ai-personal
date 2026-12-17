# Crawl4AI — local edition for personal privacy-policy research

This bundle contains the complete tracked source of the upstream Crawl4AI repository,
version 0.9.6 at the commit listed in UPSTREAM_COMMIT.txt, including its original
documentation, Docker deployment, CLI, tests and Apache-2.0 license. No upstream
source files were intentionally changed. The added files are this guide,
UPSTREAM_COMMIT.txt, setup-local.sh and the personal/ folder.

## Install on Linux Mint

Extract the ZIP, enter its top-level directory and run:

```bash
sudo apt install -y python3-venv
bash setup-local.sh
```

This installs dependencies and Chromium using the internet; the ZIP is source code,
not an offline binary installer. If the browser doctor reports missing Linux
libraries, run:

```bash
sudo .venv/bin/python -m playwright install-deps chromium
crawl4ai-doctor  # when the virtual environment is active
```

Use `.venv/bin/crawl4ai-doctor` if the environment is not active. Setup never uses
a paid API key. It may take several minutes. A fresh headless Chromium process is
used for crawling, not your personal Firefox profile.

## Crawl privacy policies

```bash
.venv/bin/python personal/privacy_crawler.py https://www.mozilla.org
```

A direct policy URL also works. For example:

```bash
.venv/bin/python personal/privacy_crawler.py https://www.mozilla.org/en-US/privacy/ --max-pages 1
```

The tool inspects links on the starting page, prioritizes likely same-host policy
links, tries common policy paths, and saves likely documents with source URLs,
text and keyword-matched snippets in a unique results/ folder. External policy
links are reported rather than followed automatically. The heuristic can miss
policies or classify unrelated pages as candidates. Inspect the source documents.
It is not a cookie/tracker audit or legal compliance assessment, and does not
bypass access controls. Only use public websites you are allowed to crawl, and
respect robots.txt and site terms.

## Optional local AI analysis

If Ollama is installed and the model is already available:

```bash
ollama list
.venv/bin/python personal/privacy_crawler.py https://www.mozilla.org --model qwen2.5:7b
```

The optional analysis sends an excerpt (up to 14,000 characters) to Ollama on
127.0.0.1, not to a paid API. AI may miss details; check the full document.
If memory is tight, use a smaller local model or omit --model. Crawling does not
need your GPU. Keep Ollama stopped when not needed to conserve memory.

## Full upstream features

Read README.md and docs/ for deep crawling, structured extraction, Markdown, CLI,
PDF support (optional dependencies), self-hosted Docker, etc.

```bash
source .venv/bin/activate
crwl --help
crawl4ai-doctor
```

## Check bundled privacy crawler tests

```bash
python3 -m unittest discover -s personal -p 'test_*.py'
```

## Build verification

Python 3.12 editable install, dependency consistency, upstream API imports and
crawler configuration initialization were verified. Three bundled tests covering
URL parsing, link discovery and policy detection passed. A full browser-backed
crawl could not be tested here because the Chromium binary download was blocked
by the build environment. The optional Ollama analysis requires your local
Ollama server and has not been exercised against a live model.
