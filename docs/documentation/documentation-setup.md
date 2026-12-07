---
tags:
  - guide
  - documentation
  - mkdocs
---

# Documentation Setup

MkDocs for this site. New site from scratch: [MkDocs setup guide](mkdocs/setup-guide.md).

## This site

```bash
git clone git@github.com:ashokkumarkola/my-notes.git
cd my-notes
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve                  # http://127.0.0.1:8000
```

## Markdown lint (optional)

```bash
code --install-extension DavidAnson.vscode-markdownlint
```

## Verify

```bash
mkdocs --version
mkdocs build --strict
```
