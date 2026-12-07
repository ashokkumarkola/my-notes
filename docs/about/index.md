# About

Personal technical knowledge base. One place for notes, commands and learning guides.

## Purpose

- Quick reference while working.
- Revision after months away from a topic.
- Learning log for new technologies.

## Stack

| Part | Tool |
|---|---|
| Content | Markdown files in Git |
| Site generator | [MkDocs](https://www.mkdocs.org) |
| Theme | [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) |
| Diagrams | Mermaid |
| Hosting | GitHub Pages |
| Deploy | GitHub Actions |

## Structure

```text
docs/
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
```

Each topic: `index.md` (landing) + `cheat-sheet.md` (quick ref) + full notes.

## How notes are written

- Short, command-first, no long theory.
- Rules: [Conventions](conventions.md).
- Templates: [Note templates](note-templates.md).
- Syntax: [Format guide](../documentation/mkdocs/format-guide.md).
- How this site was built: [Setup guide](../documentation/mkdocs/setup-guide.md).

## Contact

:fontawesome-brands-github: [ashokkumarkola](https://github.com/ashokkumarkola)
