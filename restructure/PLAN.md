# Knowledge Base Architecture and Migration Plan

!!! note "Status: executed 2026-12-07 on branch `restructure` (not committed)"
    Revised after review, the final structure differs from the original plan below:

    - `apis/`, `architecture/`, `security/` live **under `backend/`**: `backend/apis/`, `backend/security/`, `backend/architecture/` (when first note exists). There is no "Engineering" tab.
    - Shells live in **`os/shells/`**: the cross-shell cheat sheet (was `os/cheat-sheet.md`) and CMD (was `os/windows/command-prompt.md`). bash, zsh, PowerShell pages go there too.
    - `testing/` and `devops/` stay top-level, created with their first note.

    The living rules are now in `docs/about/conventions.md` → "Where does a new topic go?". This folder is history: `migrate.py` has already run and won't run again on the new tree.

Files in this folder:

| File | What it is |
|---|---|
| `PLAN.md` | This document: architecture, rules, migration steps |
| `moves.tsv` | Every file move, old path → new path. The single source the script reads |
| `nav.yml` | The new `nav:` block for `mkdocs.yml` |
| `migrate.py` | Moves files with `git mv`, rewrites links, writes nav and redirects. Dry run by default |

This folder is outside `docs/`, so MkDocs does not publish it. Remove it once the migration has been merged and has run for a while (it stays in git history).

---

## Why you keep restructuring

These problems are in the current repo:

1. **Two sorting axes at once.** Some folders sort by *what kind of thing it is* (`languages/`, `frameworks/`, `tools/`). Others sort by *what problem area it serves* (`cloud/`, `databases/`, `fullstack/`). FastAPI is a framework *and* backend, so it has two valid homes, and every new item starts the same debate.
2. **Catch-all buckets.** `tools/` holds Git, Figma and MkDocs, which have nothing in common. `fullstack/` overlaps with `frameworks/`, `databases/` and `languages/`. Any folder you could put almost anything into will eventually hold everything.
3. **No rule for folder vs page.** Nothing says when something gets its own folder, so empty placeholder pages appear (`frontend.md` and `command-prompt.md` contain only a title).
4. **A playbook mixed with knowledge.** `ubuntu-setup.md` holds git config, venv usage and psql commands. Each of these also needs a home in its topic, so the same thing ends up in two places.
5. **Folders repeated in three places.** Folder, nav entry and category tag all encode the same category, so each move touches three places.
6. **Inconsistent names.** `psql/` is the CLI's name, not the database's. `aws/aws-notes.md` repeats its folder name. The `ide/` → `editors/` rename is half done: `editors/index.md` still says "IDE", and the nav, README and conventions still say `ide/`.
7. **Duplicates.** Git has 5 pages that overlap. PostgreSQL/pgAdmin install steps appear twice in the setup page. The backend cheat sheet holds HTTP, SQL and auth material that belongs elsewhere.

## The one principle

> **File a topic by the problem domain it serves.**
> Languages are the only exception, because they serve every domain.

Two supporting rules decide the rest:

- **Tie-break:** a tool that serves *one* domain lives inside that domain (AWS CLI → `cloud/aws/`, pgAdmin → `databases/postgresql/`). A subject that serves *many* domains gets a folder of its own (Git, Docker, SSH).
- **No "kind" folders.** No `frameworks/`, `tools/`, `libraries/`, `misc/` or `other/`. "Framework" describes what kind of thing something is, not where it belongs.

---

## Deliverable 1: Final folder architecture

`●` exists after migration · `○` create only when you write the first note (never as an empty stub)

```text
docs/
├── index.md                       ● home dashboard
├── tags.md                        ● tag index
├── assets/  stylesheets/          ● site files
│
├── about/                         ● THIS site: purpose, rules, templates
│   ├── index.md                   ●
│   ├── conventions.md             ●
│   └── note-templates.md          ●
│
├── fundamentals/                  ● CS basics, no specific tool
│   ├── index.md                   ●
│   ├── networking.md              ● internet, TCP/IP, DNS, HTTP lifecycle
│   ├── data-structures.md         ○
│   ├── algorithms.md              ○
│   └── how-computers-work.md      ○ CPU, memory, processes, threads
│
├── os/
│   ├── index.md                   ●
│   ├── cheat-sheet.md             ● same task in bash / cmd / PowerShell
│   ├── linux/                     ● any distro
│   │   ├── index.md               ●
│   │   ├── commands.md            ●
│   │   ├── filesystem.md          ○ paths, permissions, links
│   │   ├── processes.md           ○ ps, kill, systemd, services
│   │   └── ssh.md                 ○ keys, agent, config, remote login, scp
│   ├── shell/                     ○ bash, zsh, scripting, terminal productivity
│   │   ├── index.md
│   │   ├── bash-scripting.md
│   │   └── terminal-productivity.md   zsh, tmux, fzf, aliases
│   ├── ubuntu/                    ● Ubuntu only: apt, snap, setup playbook
│   │   ├── index.md               ●
│   │   ├── cheat-sheet.md         ●
│   │   ├── setup.md               ● new machine checklist: install + verify only
│   │   ├── backup.md              ○ split out of setup.md
│   │   └── troubleshooting.md     ○
│   └── windows/                   ● cmd, PowerShell, WSL
│       ├── index.md  cheat-sheet.md  command-prompt.md   ●
│       └── wsl.md                 ○
│
├── languages/                     ● a language + its own runtime, package manager, build tool
│   ├── index.md                   ●
│   ├── python/                    ● index, cheat-sheet
│   │   └── environments.md        ○ venv, pip, uv, poetry
│   ├── javascript/                ● index, cheat-sheet
│   │   ├── node.md                ○ runtime: event loop, modules, nvm
│   │   └── package-managers.md    ○ npm, pnpm, yarn
│   ├── typescript/                ○ index, cheat-sheet, tsconfig.md
│   └── java/                      ● index, cheat-sheet
│       └── build-tools.md         ○ maven, gradle
│
├── frontend/                      ● browser side
│   ├── index.md  cheat-sheet.md   ●
│   ├── concepts.md                ● HTML, CSS, DOM, browser rendering
│   ├── react/                     ● index, cheat-sheet
│   ├── nextjs/                    ○
│   └── figma/                     ● UI design for the frontend
│
├── backend/                       ● server side, framework-specific + server concerns
│   ├── index.md  cheat-sheet.md  roadmap.md   ●
│   ├── fastapi/                   ● index, cheat-sheet
│   ├── express/                   ○
│   └── background-jobs.md         ○ queues, workers, schedulers
│
├── apis/                          ○ API contract, framework-agnostic
│   ├── index.md
│   ├── http.md                    methods, status codes, headers (split from backend/cheat-sheet.md)
│   ├── rest.md  graphql.md  openapi.md  websockets.md
│   └── clients/                   tools for calling APIs by hand
│       ├── index.md
│       ├── postman.md  rest-client.md  curl.md
│
├── databases/                     ● storage engines + the tools of each
│   ├── index.md                   ●
│   ├── sql/                       ● SQL the language, any engine
│   ├── postgresql/                ● index, cheat-sheet
│   │   └── pgadmin.md             ○
│   ├── mongodb/                   ● index, cheat-sheet
│   ├── redis/                     ○
│   └── migrations.md              ○ Flyway, Alembic
│
├── architecture/                  ○ design that outlives any framework
│   ├── index.md
│   ├── design-patterns.md  solid.md  system-design.md
│   └── microservices.md  caching.md  event-driven.md
│
├── testing/                       ○ automated testing + debugging
│   ├── index.md
│   ├── strategy.md                unit / integration / e2e, TDD
│   ├── pytest.md  jest.md  playwright.md
│   └── debugging.md
│
├── security/                      ○ concepts, applied in backend/frontend pages
│   ├── index.md
│   ├── authentication.md          sessions, JWT, OAuth2, OIDC
│   ├── owasp-top-10.md  secrets.md  tls.md  hashing-encryption.md
│
├── ai/                            ● LLMs, RAG, agents, ML
│   ├── index.md  cheat-sheet.md   ● terms
│   ├── llms.md                    ○ tokens, context, sampling, model choice
│   ├── embeddings.md              ○
│   ├── prompting/                 ● technique + prompt library
│   ├── rag/                       ○ index, chunking.md, vector-stores.md
│   ├── agents/                    ○ tool use, MCP, multi-agent
│   ├── langchain/                 ● index, cheat-sheet
│   ├── ollama/                    ○ local models
│   └── ml/                        ○ classical ML later
│
├── cloud/                         ● provider services
│   ├── index.md  cheat-sheet.md  concepts.md   ●
│   ├── aws/                       ● index, cheat-sheet, notes
│   │   └── cli.md                 ○
│   ├── azure/                     ● index, cheat-sheet, notes
│   └── gcp/                       ○
│
├── devops/                        ○ ship and run software, provider-agnostic
│   ├── index.md
│   ├── docker/                    index, cheat-sheet, dockerfile.md, compose.md
│   ├── kubernetes/
│   ├── ci-cd/                     index, github-actions.md
│   ├── iac/                       terraform.md, ansible.md
│   └── observability.md           logs, metrics, tracing
│
├── version-control/               ● tracking and sharing code
│   ├── index.md                   ●
│   ├── git/                       ● index, cheat-sheet, commands, concepts, notes
│   └── github/                    ● index, multiple-accounts
│       └── pull-requests.md       ○
│
├── editors/                       ● where you write code
│   ├── index.md                   ●
│   ├── vscode/                    ● index, cheat-sheet, extensions
│   └── pycharm/                   ○
│
└── documentation/                 ● writing and publishing docs
    ├── index.md                   ●
    ├── markdown.md                ○
    ├── diagrams.md                ○ Mermaid
    └── mkdocs/                    ● index, cheat-sheet, setup-guide, phases,
                                     format-guide, format-demo, config-reference
```

17 top-level folders (plus `assets/`, `stylesheets/`), at most 3 folder levels below `docs/`. The nav groups them into 9 tabs (Deliverable 6), so the top bar stays short.

---

## Deliverable 2: What each top-level folder is for

| Folder | Belongs here | Does NOT belong here | Examples | Why it's separate |
|---|---|---|---|---|
| `about/` | Rules and templates of *this* knowledge base | How MkDocs works in general (→ `documentation/`) | conventions, note templates | Meta pages about this site shouldn't sit among technical notes |
| `fundamentals/` | Computing knowledge that predates and outlives any tool | Anything you install | networking, DNS, data structures, algorithms, processes vs threads | Applies to every domain; filing it under one (e.g. backend) hides it |
| `os/` | The machine: OS, shell, terminal, remote access, package managers of the OS | Language package managers (pip, npm → `languages/`) | Linux commands, systemd, apt, snap, bash, zsh, SSH, WSL | Everything you do *before* writing code; cross-domain |
| `languages/` | A language and the tools that exist only for it: runtime, package manager, build tool, version manager | Frameworks (→ the domain they serve) | Python + uv, JavaScript + Node + npm, TypeScript, Java + Maven | Languages are used by every domain, the one justified "kind" folder |
| `frontend/` | Code that runs in the browser, and UI design for it | API design (→ `apis/`) | HTML, CSS, React, Next.js, Tailwind, Figma | Different runtime, tools and concerns than the server |
| `backend/` | Server frameworks and server-side concerns | HTTP/REST rules (→ `apis/`), auth concepts (→ `security/`) | FastAPI, Express, Django, Spring, background jobs | Framework knowledge changes fast; keeps it apart from stable concepts |
| `apis/` | The contract between systems, and clients for calling APIs by hand | Building the server (→ `backend/`), automated test code (→ `testing/`) | HTTP, REST, GraphQL, gRPC, OpenAPI, Postman, REST Client, curl | An API is consumed by frontend, mobile and other services, not owned by one framework |
| `databases/` | Storage engines, their query languages, clients and migrations | Retrieval for LLMs (vector stores → `ai/rag/`) | SQL, PostgreSQL, psql, pgAdmin, MongoDB, Redis, Flyway | Its own discipline: modelling, indexing, transactions |
| `architecture/` | How to structure systems, independent of language | Specific tools | design patterns, SOLID, system design, microservices, caching strategy | Outlives every framework; without it these get scattered across backend notes |
| `testing/` | Writing and running automated tests; debugging | Manual API calls (→ `apis/clients/`) | pytest, Jest, Playwright, TDD, debuggers | Same practices apply to frontend, backend and data |
| `security/` | Security concepts and practices | Framework-specific auth code (→ `backend/<fw>/`, linking here) | JWT, OAuth2, OIDC, OWASP, secrets, TLS, hashing | Cuts across every layer; one place for the concepts, linked from implementations |
| `ai/` | Models, techniques and AI frameworks | General Python (→ `languages/python/`) | LLMs, embeddings, prompting, RAG, agents, MCP, LangChain, Ollama | Fast-moving field with its own vocabulary |
| `cloud/` | Provider-specific services and their CLIs | Provider-agnostic tools (Docker, Terraform → `devops/`) | AWS EC2/S3/IAM, AWS CLI, Azure, GCP | Separates *where* you run from *how* you ship |
| `devops/` | Packaging, shipping, running and observing software, on any provider | Provider services (→ `cloud/`) | Docker, Compose, Kubernetes, GitHub Actions, Terraform, Ansible, Prometheus | Practices and tools that work the same on any cloud or on-prem |
| `version-control/` | Tracking changes, and the platforms that host them | CI pipelines (GitHub Actions → `devops/ci-cd/`) | Git, GitHub, GitLab, branching models, PRs | Concepts (git) and hosting platforms (github) kept apart, both in one domain |
| `editors/` | Where you write code: editors, IDEs, their extensions | What the extensions are about (REST Client → `apis/clients/`) | VS Code, PyCharm, Vim, Cursor | Your workspace, not part of any product |
| `documentation/` | Writing and publishing technical docs | This site's own rules (→ `about/`) | Markdown, Mermaid, MkDocs, docstrings | Docs-as-code is a skill on its own |

---

## Deliverable 3: Migration mapping

Every path relative to `docs/`. "Stays" = no change. `moves.tsv` is the authoritative copy the script uses.

### Files

| Current location | Recommended location | Reason |
|---|---|---|
| `index.md` | stays | Homepage |
| `tags.md` | stays | Tag index |
| `about.md` | `about/index.md` | Becomes a section with the site's rules. URL `/about/` unchanged |
| `assets/favicon.svg` | stays | Site asset |
| `stylesheets/extra.css` | stays | Site asset |
| `cloud/index.md` | stays | Already domain-based |
| `cloud/cheat-sheet.md` | stays | |
| `cloud/cloud-concepts.md` | `cloud/concepts.md` | File name repeats folder; standard name |
| `cloud/aws/index.md` | stays | |
| `cloud/aws/cheat-sheet.md` | stays | |
| `cloud/aws/aws-notes.md` | `cloud/aws/notes.md` | File name repeats folder |
| `cloud/azure/index.md` | stays | |
| `cloud/azure/cheat-sheet.md` | stays | |
| `cloud/azure/azure-notes.md` | `cloud/azure/notes.md` | File name repeats folder |
| `databases/index.md` | stays | |
| `databases/sql/index.md` | stays | SQL the language, engine-agnostic |
| `databases/sql/cheat-sheet.md` | stays | |
| `databases/psql/index.md` | `databases/postgresql/index.md` | `psql` is the CLI; the folder is the database |
| `databases/psql/cheat-sheet.md` | `databases/postgresql/cheat-sheet.md` | Same |
| `databases/mongodb/index.md` | stays | |
| `databases/mongodb/cheat-sheet.md` | stays | |
| `editors/index.md` | stays (was `ide/index.md`) | Rename already done in your working tree; fix its "# IDE" title |
| `editors/vscode/index.md` | stays (was `ide/vscode/index.md`) | |
| `editors/vscode/cheat-sheet.md` | stays (was `ide/vscode/cheat-sheet.md`) | |
| `editors/vscode/extensions.md` | stays (was `ide/vscode/extensions.md`) | |
| `frameworks/index.md` | removed → redirects to home | "Frameworks" is a kind, not a domain. Link-only page |
| `frameworks/react/index.md` | `frontend/react/index.md` | React serves the frontend |
| `frameworks/react/cheat-sheet.md` | `frontend/react/cheat-sheet.md` | |
| `frameworks/fastapi/index.md` | `backend/fastapi/index.md` | FastAPI serves the backend |
| `frameworks/fastapi/cheat-sheet.md` | `backend/fastapi/cheat-sheet.md` | |
| `fullstack/index.md` | removed → redirects to home | Frontend and backend become their own domains. Link-only page |
| `fullstack/backend/index.md` | `backend/index.md` | Promoted to a domain |
| `fullstack/backend/cheat-sheet.md` | `backend/cheat-sheet.md` | Then split: HTTP/REST/curl → `apis/http.md`, SQL → `databases/sql/`, auth → `security/` |
| `fullstack/backend/backend-roadmap.md` | `backend/roadmap.md` | File name repeats folder |
| `fullstack/backend/backend-notes.md` | `fundamentals/networking.md` | Content is internet, HTTP, DNS: networking basics, not backend |
| `fullstack/frontend/index.md` | `frontend/index.md` | Promoted to a domain |
| `fullstack/frontend/cheat-sheet.md` | `frontend/cheat-sheet.md` | |
| `fullstack/frontend/frontend.md` | `frontend/concepts.md` | Standard name. Currently empty: fill it or remove it later |
| `genai/index.md` | `ai/index.md` | "GenAI" is too narrow: agents, ML and embeddings will come |
| `genai/cheat-sheet.md` | `ai/cheat-sheet.md` | |
| `genai/prompts/index.md` | `ai/prompting/index.md` | Folder named after the technique, holds both technique notes and prompt library |
| `genai/prompts/prompt.md` | `ai/prompting/refactor-react-page.md` | Name says what the prompt does |
| `genai/langchain/index.md` | `ai/langchain/index.md` | |
| `genai/langchain/cheat-sheet.md` | `ai/langchain/cheat-sheet.md` | |
| `languages/index.md` | stays | |
| `languages/python/index.md` | stays | |
| `languages/python/cheat-sheet.md` | stays | |
| `languages/javascript/index.md` | stays | |
| `languages/javascript/cheat-sheet.md` | stays | |
| `languages/java/index.md` | stays | |
| `languages/java/cheat-sheet.md` | stays | |
| `os/index.md` | stays | |
| `os/cheat-sheet.md` | stays | Cross-OS comparison: belongs at OS level |
| `os/ubuntu/index.md` | stays | |
| `os/ubuntu/cheat-sheet.md` | stays | |
| `os/ubuntu/ubuntu-setup.md` | `os/ubuntu/setup.md` | File name repeats folder. Then trim to install+verify only (see step 6) |
| `os/ubuntu/terminal.md` | `os/linux/commands.md` | Content is ls/tree/basic commands: works on any distro |
| `os/windows/index.md` | stays | |
| `os/windows/cheat-sheet.md` | stays | |
| `os/windows/command-prompt.md` | stays | Currently empty: fill or remove later |
| `tools/index.md` | removed → redirects to home | Catch-all category dissolved. Link-only page |
| `tools/git/index.md` | `version-control/git/index.md` | Git is a domain, not a utility |
| `tools/git/cheat-sheet.md` | `version-control/git/cheat-sheet.md` | |
| `tools/git/git-commands.md` | `version-control/git/commands.md` | File name repeats folder |
| `tools/git/git-notes.md` | `version-control/git/concepts.md` | Content is concepts (working/staging/remote) |
| `tools/git/git.md` | `version-control/git/notes.md` | Then merge its 2 `git tag` lines into the cheat sheet and remove it |
| `tools/git/add-ssh-keys.md` | `version-control/github/multiple-accounts.md` | Content is work + personal GitHub accounts: GitHub-specific |
| `tools/figma/index.md` | `frontend/figma/index.md` | UI design serves the frontend only |
| `tools/figma/cheat-sheet.md` | `frontend/figma/cheat-sheet.md` | |
| `tools/mkdocs/index.md` | `documentation/mkdocs/index.md` | Docs tooling |
| `tools/mkdocs/cheat-sheet.md` | `documentation/mkdocs/cheat-sheet.md` | |
| `tools/mkdocs/mkdocs-setup-guide.md` | `documentation/mkdocs/setup-guide.md` | File name repeats folder |
| `tools/mkdocs/mkdocs-phases.md` | `documentation/mkdocs/phases.md` | |
| `tools/mkdocs/mkdocs-format-guide.md` | `documentation/mkdocs/format-guide.md` | |
| `tools/mkdocs/format-demo.md` | `documentation/mkdocs/format-demo.md` | |
| `tools/mkdocs/mkdocs-yml-reference.md` | `documentation/mkdocs/config-reference.md` | |
| `tools/mkdocs/conventions.md` | `about/conventions.md` | Rules of *this* site, not of MkDocs |
| `tools/mkdocs/note-template.md` | `about/note-templates.md` | Same |
| — | `fundamentals/index.md` | New landing page |
| — | `os/linux/index.md` | New landing page |
| — | `version-control/index.md` | New landing page |
| — | `version-control/github/index.md` | New landing page |
| — | `documentation/index.md` | New landing page |

### Folders

| Current | Recommended | Reason |
|---|---|---|
| `cloud/` | stays | Domain |
| `databases/` | stays | Domain |
| `databases/psql/` | `databases/postgresql/` | Name the database, not its CLI |
| `editors/` (was `ide/`) | stays | "Editors" covers editors and IDEs |
| `frameworks/` | dissolved into `frontend/`, `backend/` | Kind folder: the root cause of the FastAPI question |
| `fullstack/` | dissolved into `frontend/`, `backend/`, `fundamentals/` | Overlapped frameworks, databases, languages |
| `genai/` | `ai/` | Broader, future-proof |
| `genai/prompts/` | `ai/prompting/` | Named after the technique |
| `languages/` | stays | The one justified kind folder |
| `os/` | stays, gains `linux/` (and later `shell/`) | Split distro-agnostic from Ubuntu-only |
| `tools/` | dissolved into `version-control/`, `frontend/`, `documentation/`, `about/` | Catch-all bucket |

### Content follow-ups (done by hand after the move, one commit each)

| Where | What |
|---|---|
| `index.md` | Dashboard cards for Frameworks, Fullstack, Tools now link to home. Replace with the 9 tabs |
| `editors/index.md` | Title says "# IDE" |
| 5 new landing pages | Fill the link tables |
| `version-control/git/` | Merge `notes.md` into `cheat-sheet.md`; check `commands.md` vs `cheat-sheet.md` overlap |
| `backend/cheat-sheet.md` | Split HTTP/status codes/REST/curl → `apis/http.md`; auth terms → `security/authentication.md` |
| `os/ubuntu/setup.md` | Keep install + verify only; move git config, venv/uv usage, psql commands, backup to their topics |
| `README.md`, `about/index.md`, `about/conventions.md` | Update the structure trees and category list |
| `mkdocs.yml` `tags_allowed` | Replace category tags (Deliverable 6) |
| `ai/prompting/refactor-react-page.md` | Names a component from your work (`MasterLidoMappingManagement`) on a public site. Make it generic if that matters |

---

## Deliverable 4: Rules for future categorization

### Decision procedure

Go in order; stop at the first "yes".

1. **Is it about this knowledge base itself?** → `about/`
2. **Is it a programming language, or something that exists only for one language** (its runtime, package manager, version manager, build tool)? → `languages/<lang>/`
3. **Is it knowledge with no tool to install, true across all of software?** → `fundamentals/` (how computers and networks work), `architecture/` (how to structure software), `security/` (how to protect it)
4. **Which product domain does it serve?** → `frontend/`, `backend/`, `apis/`, `databases/`, `ai/`, `testing/`, `cloud/`, `devops/`
5. **Is it part of your workstation and workflow rather than the product?** → `os/` (the machine and shell), `editors/` (where you write), `version-control/` (how you track), `documentation/` (how you write docs)

**Tie-break:** serves one domain → inside that domain. Serves several → its own folder in the most general domain it fits.

**Folder or page?**

- A technology you *study* (it will have concepts, commands, gotchas) → folder with `index.md` from day one. A future move is then never needed.
- A utility you just *use*, or a sub-tool of something bigger → one page in its parent (`cloud/aws/cli.md`, `apis/clients/postman.md`). Promote to a folder only if it reaches 3+ pages.
- Not sure where it goes → write it in the nearest topic's `notes.md` (the inbox, see Deliverable 5), and sort it later. Never create a new category just to hold one page.

### Examples

| Topic | Location | Why |
|---|---|---|
| Node.js | `languages/javascript/node.md` | The JavaScript runtime. It runs backend servers *and* frontend build tools, so it belongs to the language, not to either side. Promote to `node/` if it grows |
| Express.js | `backend/express/` | A server framework; filed by the layer it builds |
| FastAPI | `backend/fastapi/` | Same rule. "Framework" is what kind of thing it is; "backend" is what it's for |
| React | `frontend/react/` | Builds browser UIs |
| TypeScript | `languages/typescript/` | Its own language: type system, compiler, tsconfig. That it compiles to JS doesn't make it part of `javascript/` |
| Git | `version-control/git/` | Version control is a field with its own concepts (commits, branching models), not a utility. `tools/` was a dumping ground |
| GitHub | `version-control/github/` | Hosting platform kept separate from git concepts. Its CI (Actions) → `devops/ci-cd/`, because that's CI, not version control |
| SSH | `os/linux/ssh.md` | A remote-access protocol used by git, servers and cloud VMs, so it belongs to the machine. GitHub-specific key setup stays in `github/multiple-accounts.md`, linking here |
| Docker | `devops/docker/` | Packages and runs software the same way everywhere. Even local use answers "how does this ship and run". It serves many domains → its own folder |
| Kubernetes | `devops/kubernetes/` | Orchestration, provider-agnostic. EKS/AKS get a page under `cloud/<provider>/` that links here |
| AWS CLI | `cloud/aws/cli.md` | Only useful for AWS. Serves one domain → inside it |
| PostgreSQL | `databases/postgresql/` | A storage engine. psql, pgAdmin and pgvector are its tools → pages inside |
| MongoDB | `databases/mongodb/` | Same |
| Postman | `apis/clients/postman.md` | It calls APIs by hand. `testing/` is for automated tests in code. Separates API design (`apis/*.md`) from API tools (`apis/clients/`) |
| REST Client | `apis/clients/rest-client.md` | Same job as Postman. It's a VS Code extension, but filed by job; `editors/vscode/extensions.md` links to it |
| LangChain | `ai/langchain/` | An AI framework. Python-based, but serves AI only |
| RAG | `ai/rag/` | A technique, not a tool. Vector stores live inside it because you only meet them through retrieval |
| Ollama | `ai/ollama/` | Runs LLMs locally. Serves AI only |
| VS Code | `editors/vscode/` | Where you write code |
| MkDocs | `documentation/mkdocs/` | A docs-as-code tool. This site's own conventions → `about/` |
| Bash | `os/shell/` | You use it to drive and automate the machine, not to build products. Scripts, zsh and terminal productivity sit together |
| Linux commands | `os/linux/commands.md` | Work on any distro. Ubuntu-only things (apt, snap, the setup playbook) → `os/ubuntu/` |

---

## Deliverable 5: Per-topic page convention

Fixed names, created only when there's content for them. Small topics have 2 files; big ones grow by adding subtopic pages, never by nesting folders.

```text
<topic>/
├── index.md            REQUIRED  1-line what/why + table of pages + Related
├── cheat-sheet.md      when you have commands/syntax: tables, code, no prose
├── concepts.md         how it works, mental model, terms
├── setup.md            configuration beyond install: config files, first project
├── <subtopic>.md       deep dive on one feature: compose.md, branching.md, rag-chunking.md
├── troubleshooting.md  error message → cause → fix table
└── notes.md            INBOX: unsorted learning. Sort into the pages above every few weeks
```

Rules:

- **Use only these names.** No `fundamentals.md` *and* `concepts.md`, no `<topic>-notes.md`. A file name never repeats its folder (`aws/notes.md`, not `aws/aws-notes.md`).
- **Install commands live in one place: `os/ubuntu/setup.md`** (the new-machine checklist). Topic `setup.md` covers what comes *after* installing. The checklist links to it.
- **`notes.md` is a relief valve.** When you're unsure where something goes, it goes in `notes.md` of the closest topic. Deciding later is cheaper than restructuring now.
- **No empty pages.** Don't create a page until you write in it (`frontend/concepts.md` and `os/windows/command-prompt.md` are empty today).
- **Split at ~300 lines,** by subtopic, in the same folder.

Typical sizes:

| Size | Files | Example |
|---|---|---|
| Small | `index.md` + `cheat-sheet.md` | `languages/java/` |
| Medium | + `concepts.md`, `notes.md` | `cloud/aws/` |
| Large | + `setup.md`, `<subtopic>.md` × n, `troubleshooting.md` | `version-control/git/`, `devops/docker/` |

---

## Deliverable 6: MkDocs integration

### Folders are URLs, tabs are presentation

Folders decide URLs. Keep them stable and sorted by domain. The **nav groups folders into tabs**, and regrouping tabs is just a `mkdocs.yml` edit: no files move, no links break. This is what stops future reorganising: if a grouping feels wrong, change the tab, not the folder.

| Tab | Folders |
|---|---|
| Home | `index.md`, `about/`, `tags.md` |
| Foundations | `fundamentals/`, `os/` |
| Languages | `languages/` |
| Web | `frontend/`, `backend/`, `apis/` |
| Databases | `databases/` |
| AI | `ai/` |
| Infrastructure | `cloud/`, `devops/` |
| Engineering | `architecture/`, `testing/`, `security/` (add when the first one has content) |
| Workflow | `version-control/`, `editors/`, `documentation/` |

`nav.yml` holds the ready version for today's content.

### Naming

| Thing | Rule | Example |
|---|---|---|
| Folders, files | lowercase, hyphens, full names, no abbreviations | `postgresql/`, `version-control/`, `kubernetes/` (not `psql/`, `vc/`, `k8s/`) |
| File names | from the fixed list in Deliverable 5, or a subtopic noun | `compose.md`, not `docker-compose-notes.md` |
| Nav labels | Title Case, short | `Cheat Sheet`, `Multiple Accounts` |
| Index pages | no label in nav (`navigation.indexes` makes the section title clickable) | `- version-control/index.md` |
| Page H1 | matches the nav label | `# Multiple Accounts` |

### Index pages

- **Category** (`backend/index.md`): one line on what the domain covers + a table of topics with one-line descriptions.
- **Topic** (`backend/fastapi/index.md`): one line on what it is + a table of its pages + `## Related`.
- Nothing else. Content lives in the other pages, so index pages never need rewriting when content grows.

### Keeping menus small

- Tabs (already on) show only one domain's sidebar at a time.
- At most ~8 pages per topic in the nav. Beyond that, split into subtopic pages and link them from `index.md`.
- Planned topics (`○` in the tree) don't exist until written, so no empty entries.
- Optional: add `navigation.prune` to `theme.features`: Material then renders only the visible part of the nav into each page.

### Tags

Folders already say the category, so **drop category tags** (`cloud`, `fullstack`, `tools`, `ide`, `genai`…). Keep:

- **page type**: `cheat-sheet`, `notes`, `guide`, `roadmap`, `prompt`
- **cross-cutting topics** a folder can't express: `ssh`, `auth`, `docker`, `postgresql`, so a tag page gathers e.g. every page mentioning SSH across `os/`, `version-control/` and `cloud/`.

### Links when moving files

- Always link with **relative paths to `.md` files** (`../../databases/postgresql/index.md`). MkDocs validates these and rewrites them to URLs. Never link to your own site's URLs.
- `mkdocs build --strict` (already in CI) fails on broken links, missing anchors and pages left out of the nav.
- Every move of a published page gets a line in `redirects.redirect_maps`, so links you shared elsewhere and search-engine results keep working. `migrate.py` generates all 48 for this migration.
- For a single move later, no script needed:

```bash
git mv docs/old/page.md docs/new/page.md           # keeps history
grep -rn 'page.md' docs mkdocs.yml                 # every link and nav entry to fix
# fix links, nav, and add:  old/page.md: new/page.md  under redirect_maps
mkdocs build --strict                              # must pass
```

---

## Deliverable 7: Migration plan

Tested on a full copy of this repo on 2026-12-07: dry run, apply, strict build, redirect check, content check. Results are in each step.

Nothing touches `main` until step 7. Until you merge, the original stays on `main`, in a tag and in an offline backup.

### Step 0: Tools

```bash
cd ~/Documents/ASHOKA/LEARN/my-notes
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### Step 1: Commit current work, back up, branch

Your working tree has the `ide/` → `editors/` move and Ubuntu edits uncommitted. Fix the 3 broken anchors they add first, or the strict build fails:

| File | Problem |
|---|---|
| `os/ubuntu/cheat-sheet.md` | links to `#update-and-clean`, which is on the setup page, not this one |
| `os/ubuntu/ubuntu-setup.md` | links to `#troubleshooting` and `#maintenance`; neither section exists |

```bash
git add -A                                    # records ide/ -> editors/ as renames
git commit -m "docs: move ide to editors, ubuntu setup edits"
# do NOT push yet: main's nav still lists ide/, so CI would fail

git tag pre-restructure                        # named restore point
git bundle create ../my-notes-pre-restructure.bundle --all     # full offline copy incl. history
tar -czf ../my-notes-pre-restructure.tar.gz --exclude=.venv --exclude=site .   # plain-file copy
git switch -c restructure                      # all work happens here
```

`git bundle` creates one file holding the whole repo; `git clone ../my-notes-pre-restructure.bundle` restores it anywhere.

### Step 2: Dry run

```bash
python3 restructure/migrate.py
```

Prints every move, every link it will change (old line → new line), the redirects, and links that were already unresolvable. Changes nothing. Expected: 42 moves, 3 removed landing pages, 5 new landing pages, 40 files with link changes, 48 redirects. The "did not resolve" list is example links inside your MkDocs guides and templates (`page.md`, `../other/note.md`); they are correctly left alone.

The script refuses to run if the plan is inconsistent: a source missing, a target existing, nav not matching the new tree exactly.

### Step 3: Apply

```bash
python3 restructure/migrate.py --apply
```

Refuses unless the tree is clean and you're not on `main`. Then it `git mv`s files, `git rm`s the 3 link-only landing pages, creates 5 landing pages, rewrites links, replaces `nav:` and fills `redirect_maps` in `mkdocs.yml`, and removes folders that became empty. It never commits.

### Step 4: Build and validate

```bash
mkdocs build --strict          # must end "Documentation built", no warnings
mkdocs serve                   # open http://127.0.0.1:8000, click through every tab
```

Check that an old URL redirects:

```bash
grep -o 'url=[^"]*' site/tools/git/git-commands/index.html
# expected: url=../../../version-control/git/commands/
```

### Step 5: Verify nothing was lost

```bash
git add -A
git diff --cached -M30% --name-status pre-restructure | cut -c1 | sort | uniq -c
```

Expected: `42 R` (renamed), `19 M` (link edits), `5 A` (new landing pages), `3 D` (removed landing pages). Then show every changed line that isn't a link change:

```bash
git diff --cached -M30% pre-restructure -- docs | grep -E '^[-+][^-+]' | grep -vE '\]\([^)]*\.md'
```

Expected output: only the headings and empty tables of the 5 new landing pages (`+`) and of the 3 removed ones: `# Frameworks`, `# Fullstack`, `# Tools` (`-`). Any other `-` line means content was lost: stop and investigate.

### Step 6: Commit, then content follow-ups

```bash
git commit -m "docs: restructure into domain-based folders"
```

Then work through "Content follow-ups" in Deliverable 3, one commit each, running `mkdocs build --strict` before every commit.

### Step 7: Merge and deploy

```bash
git switch main
git merge --no-ff restructure
mkdocs build --strict
git push                          # CI builds and deploys
```

After deploy, open 2–3 old URLs on the live site (e.g. `/tools/git/git-commands/`) and confirm they redirect.

### Rollback

| When | How |
|---|---|
| Before merging | `git switch main` (main was never touched). Delete the branch when sure: `git branch -D restructure` |
| After merging, before push | `git reset --hard pre-restructure` (only affects your local main, which matches the tag) |
| After push | `git revert -m 1 <merge-commit>` (new commit that undoes it; history kept) |
| Repo damaged | `git clone ../my-notes-pre-restructure.bundle my-notes-restored` |

### Step 8: Clean up (a few weeks later)

Remove `restructure/` (it stays in history) and the backup files once you no longer need them. Keep the `pre-restructure` tag.
