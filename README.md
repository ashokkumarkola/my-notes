# My Notes

Personal technical knowledge base. Markdown notes in `docs/`, published at **<https://ashokkumarkola.github.io/my-notes/>** with [MkDocs](https://www.mkdocs.org) + [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

## Quick start

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve                      # http://127.0.0.1:8000
```

## Commands

| Task | Command |
|---|---|
| Live preview | `mkdocs serve` |
| Build, fail on warnings | `mkdocs build --strict` |
| Output folder | `site/` (git-ignored) |
| Deploy | Push to `main` → GitHub Actions → GitHub Pages |

## Structure

```text
docs/
├── index.md          homepage dashboard
├── tags.md           tag index (auto)
├── assets/           favicon, shared images
├── stylesheets/      extra.css (custom styles)
├── about/            this site: conventions, templates
├── fundamentals/     networking, CS basics
├── os/               shells, Linux, Ubuntu, Windows
├── languages/        Python, JavaScript, Java (+ runtimes, package managers)
├── frontend/         React, Figma
├── backend/          FastAPI, APIs, security
├── databases/        SQL, PostgreSQL, MongoDB
├── ai/               prompting, LangChain
├── cloud/            AWS, Azure
├── devops/           Docker, Kubernetes, Terraform
├── version-control/  Git, GitHub
├── editors/          VS Code
└── documentation/    MkDocs
mkdocs.yml           site config + navigation
requirements.txt     Python dependencies (pinned)
.github/             deploy workflow, dependabot
```

Each folder: `index.md` (landing) + `cheat-sheet.md` (quick reference).

## Add a note

1. Create `docs/<category>/<topic>/<note>.md` with a `# Title`.
2. Add it to `nav` in `mkdocs.yml`.
3. Run `mkdocs build --strict`.

Guides: [setup](docs/tools/mkdocs/mkdocs-setup-guide.md) · [format](docs/tools/mkdocs/mkdocs-format-guide.md) · [conventions](docs/tools/mkdocs/conventions.md) · [templates](docs/tools/mkdocs/note-template.md)
