---
tags:
  - guide
  - documentation
  - mkdocs
---

# MkDocs Setup Guide

Step-by-step setup of this knowledge base with MkDocs + Material for MkDocs, hosted on GitHub Pages.
Commands first, one-line reason after.

Related guides:

- [Format Guide](format-guide.md): Markdown syntax for every format
- [mkdocs.yml Reference](config-reference.md): every config key, one line each
- [Note Templates](../../about/note-templates.md): skeletons for new notes
- [Conventions](../../about/conventions.md): naming, structure, Git rules

## Quick reference

| Task | Command |
|---|---|
| Activate venv | `source .venv/bin/activate` |
| Leave venv | `deactivate` |
| Install deps | `pip install -r requirements.txt` |
| Live preview | `mkdocs serve` → <http://127.0.0.1:8000> |
| Preview on other port | `mkdocs serve -a 127.0.0.1:8001` |
| Build site | `mkdocs build` |
| Build, fail on warnings | `mkdocs build --strict` |
| Check version | `mkdocs --version` |

## Phases overview

| Phase | Work | Result | Status |
|---|---|---|---|
| 0 | Safety checkpoint | Clean working tree | Done |
| 1 | Local setup | Site runs locally | Done |
| 2 | Restructure notes | Lowercase paths, all `.md` | Done |
| 3 | Configure `mkdocs.yml` | Tabs, sidebar, theme, search | Done |
| 4 | Markdown extensions | Code, callouts, Mermaid | Done |
| 5 | Homepage + about | Landing dashboard | Done |
| 6 | Tags + related links | Tag index, cross-links | Done (content: ongoing) |
| 7 | Deploy | Live on GitHub Pages | Done |
| 8 | Extras | Dates, redirects, CSS, Dependabot, pinned SHAs | Done (blog, social, offline, domain: skipped) |

---

## Phase 0: Safety checkpoint

Goal: start every phase from a clean tree, so each phase is one reviewable diff.

```bash
git status                  # what changed
git diff                    # review edits
```

Option A, commit:

```bash
git add docs/
git commit -m "notes: <what changed>"
```

Option B, stash:

```bash
git stash push -u -m "wip"  # -u = include untracked
git stash list
git stash pop               # restore
```

Optional branch for isolated work:

```bash
git switch -c <branch-name>
```

Done when: `git status` → `nothing to commit, working tree clean`.

---

## Phase 1: Local setup

### 1. Check Python (3.10+)

```bash
python3 --version
```

### 2. Create virtual env

```bash
python3 -m venv .venv
source .venv/bin/activate   # prompt shows (.venv)
deactivate                  # leave venv
```

Why: keeps packages out of system Python.

### 3. Create `requirements.txt`

```text
mkdocs-material
mkdocs>=1.6,<2
```

Why: same environment everywhere (laptop, CI).
Why `<2`: MkDocs 2.0 breaks plugins and themes. Material stays on 1.x.

```bash
pip install -r requirements.txt
mkdocs --version
```

### 4. Create `.gitignore`

```gitignore
.venv/
site/
__pycache__/
```

Why: venv and build output never go into Git.

### 5. Create minimal `mkdocs.yml` (repo root)

```yaml
site_name: My Knowledge Base
docs_dir: docs
theme:
  name: material
```

No `nav` yet. Sidebar is built from folders automatically.

### 6. Create `docs/index.md`

```markdown
# My Knowledge Base

Personal technical notes.
```

Why: without it, home page = 404.

### 7. Run and build

```bash
mkdocs serve                # live preview, auto-reload on save
mkdocs build                # output → site/
git status                  # site/ and .venv/ must NOT appear
```

### 8. Commit

```bash
git add .gitignore requirements.txt mkdocs.yml docs/index.md
git commit -m "chore: add minimal mkdocs material setup"
```

---

## Phase 2: Restructure notes

Goal: lowercase URL-friendly paths, every note `.md`, every section has `index.md`.

### Rules

- Lowercase, hyphens, no spaces: `async-programming.md`.
- Always `git mv`, never plain `mv`. Keeps file history.
- Commit renames first, content edits second. Clean diffs.
- Big topic → folder with `index.md`: `aws.md` → `aws/index.md`. Split later without URL change.
- Only `.md` files become pages. Convert `.sh`, `.bash`, `.cmd` notes to `.md` with code fences.

### 1. Rename folders and files

```bash
git mv docs/CLOUD docs/cloud                        # Linux: one step
git mv docs/CLOUD docs/tmp && git mv docs/tmp docs/cloud   # Windows/macOS: case-only rename
git mv docs/cloud/aws/aws.md docs/cloud/aws/index.md
git mv docs/os/ubuntu/terminal.bash docs/os/ubuntu/terminal.md
```

### 2. Commit renames only

```bash
git status                  # every line = R (renamed)
git commit -m "refactor: lowercase docs paths"
```

### 3. Fix content

Converted script note → title + one fenced block:

````markdown
# Ubuntu Terminal

```bash
cd ..
ls -la
```
````

Why fence: without it, every `# comment` line renders as a heading.

Every page gets one `# Title` on line 1. Without it, MkDocs uses the filename.

### 4. Add section `index.md`

```markdown
# Git

Version control notes.

- [Git commands](git-commands.md)
- [Add SSH keys](add-ssh-keys.md)
```

Links are relative to the current file.

### 5. Verify

```bash
find docs -name '*[A-Z]*'          # expect: nothing
find docs -type f ! -name '*.md'   # expect: nothing (images allowed later)
mkdocs build --strict              # fails on broken links
```

### 6. Commit

```bash
git add -A                         # -A records moves as renames
git commit -m "docs: add section index pages, fix converted notes"
```

---

### 7. Restructure log

Changes after first restructure. Same rules: `git mv`, renames committed separately, `nav` updated, strict build.

| Change | Why |
|---|---|
| `git/`, `mkdocs/` → `tools/git/`, `tools/mkdocs/` | Group tools under one tab |
| `learn/` → `fullstack/` | Clearer category name |
| New `languages/`, `frameworks/`, `databases/`, `tools/figma/`, `genai/langchain/` | Planned topics |
| `cloud/index.md`, `aws/index.md`, `azure/index.md` notes → `cloud-concepts.md`, `aws-notes.md`, `azure-notes.md` | Free `index.md` for landing page |
| `install/` removed | Merged into `os/ubuntu/install-softwares.md` |
| Every folder: `index.md` + every topic: `cheat-sheet.md` | Consistent landing + quick reference |

Move a note whose `index.md` holds content:

```bash
git mv docs/cloud/index.md docs/cloud/cloud-concepts.md   # keep history
# create new docs/cloud/index.md as landing page
grep -rn "cloud/index.md" docs/ mkdocs.yml                # fix links + nav
mkdocs build --strict
```

Add new topic:

```bash
mkdir -p docs/<category>/<topic>
# create index.md + cheat-sheet.md (see Conventions → Page roles)
# add both to nav in mkdocs.yml
mkdocs build --strict
```

---

## Phase 3: Configure `mkdocs.yml`

Goal: top tabs, sidebar, light/dark toggle, search, breadcrumbs, controlled menu order.

### 1. Plan tabs

Top-level `nav` entries = header tabs. Rule: one tab per folder directly under `docs/`. Subfolders = sidebar groups (`navigation.sections`).

```text
Home | Cloud | Languages | Frameworks | Databases | Fullstack | OS | IDE | GenAI | Tools
        └── sidebar groups: AWS, Azure
```

`nav` labels and order are display only. Files and URLs stay unchanged.

### 2. Write `mkdocs.yml`

Full annotated keys: [mkdocs.yml Reference](config-reference.md). Skeleton:

```yaml
site_name: My Knowledge Base
site_description: Personal technical notes and learning guides
copyright: Copyright &copy; 2026 <name>
docs_dir: docs

theme:
  name: material
  palette:                       # light + dark with toggle
    - media: "(prefers-color-scheme: light)"
      scheme: default
      toggle: { icon: material/brightness-7, name: Switch to dark mode }
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      toggle: { icon: material/brightness-4, name: Switch to light mode }
  features:
    - navigation.tabs            # top tabs
    - navigation.sections        # sidebar groups as headings
    - navigation.indexes         # folder index.md = section page
    - navigation.path            # breadcrumbs
    - navigation.top             # back-to-top
    - navigation.footer          # prev/next
    - toc.follow
    - search.suggest
    - search.highlight

plugins:
  - search                       # re-add when plugins: is listed

validation:                      # make --strict catch more
  omitted_files: warn            # page not in nav
  anchors: warn                  # broken #heading links

nav:
  - Home: index.md
  - Cloud:
      - cloud/index.md           # no label = section landing page
      - AWS: cloud/aws/index.md
```

Why each block:

- `palette` list of 2 = automatic toggle button.
- `features` = UI behaviours, no extra install.
- `validation` = default only logs broken anchors as info; `warn` makes `--strict` fail.
- Explicit `nav` = fixed order. Omit `nav` = auto, alphabetical from folders.

### 3. Run and check

```bash
mkdocs serve
```

| Check | Expected |
|---|---|
| Header | One tab per `docs/` folder |
| Click section tab | Opens its `index.md` |
| Sun/moon icon | Toggles theme |
| Page top | Breadcrumbs |
| Page bottom | Prev/next links |
| Search | Suggestions + highlighted matches |

### 4. Strict build

```bash
mkdocs build --strict
```

| Message | Fix |
|---|---|
| `... not included in the "nav"` | Add page to `nav` or `not_in_nav:` |
| `... included in the 'nav' configuration, which is not found` | Fix path (relative to `docs/`) |
| `... no such anchor` | Fix heading slug in link |
| `while parsing a block mapping` | YAML indent: spaces, 2 per level |

### 5. Commit

```bash
git add -A
git commit -m "chore: configure mkdocs theme, navigation, search, validation"
```

Rule from now on: new page = create file → add `nav` line → `mkdocs build --strict`.

## Phase 4: Markdown extensions

Goal: callouts, tabs, highlighted code, copy buttons, Mermaid, task lists, icons render.

### 1. Add extensions to `mkdocs.yml`

```yaml
markdown_extensions:
  # Python-Markdown built-ins
  - toc:
      permalink: true            # ¶ anchor on headings
  - tables
  - attr_list                    # { width="300" }, { .md-button }
  - md_in_html                   # markdown inside <div markdown>
  - admonition                   # !!! note
  - def_list
  - footnotes
  - abbr
  # Code
  - pymdownx.highlight:
      anchor_linenums: true
      line_spans: __span
      pygments_lang_class: true
  - pymdownx.inlinehilite
  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
  # Blocks
  - pymdownx.details             # ??? collapsible
  - pymdownx.tabbed:
      alternate_style: true      # === "Tab"
  - pymdownx.tasklist:
      custom_checkbox: true
  # Inline
  - pymdownx.mark                # ==highlight==
  - pymdownx.caret               # ^^insert^^, x^2^
  - pymdownx.tilde               # ~~strike~~, H~2~O
  - pymdownx.keys                # ++ctrl+c++
  - pymdownx.emoji:
      emoji_index: !!python/name:material.extensions.emoji.twemoji
      emoji_generator: !!python/name:material.extensions.emoji.to_svg
```

Why: plain Python-Markdown knows basic syntax only. `pymdownx` = PyMdown Extensions, installed with `mkdocs-material`. No new `pip install`.

### 2. Add content features

```yaml
theme:
  features:
    - content.code.copy          # copy button
    - content.code.annotate      # # (1)! annotations
    - content.tabs.link          # same-label tabs switch together
    - content.tooltips           # styled tooltips
```

### 3. Fix VS Code YAML errors

`.vscode/settings.json`:

```json
{
  "yaml.customTags": [
    "!!python/name:pymdownx.superfences.fence_code_format",
    "!!python/name:material.extensions.emoji.twemoji",
    "!!python/name:material.extensions.emoji.to_svg"
  ]
}
```

Why: editor flags `!!python/name:` as unknown tag. Build unaffected.

### 4. Create demo page

`docs/tools/mkdocs/format-demo.md`: one live example per format, outside code blocks. Add to `nav`.

Why: guide shows syntax, demo shows result.

### 5. Run and check

```bash
mkdocs serve                       # restart after mkdocs.yml change
mkdocs build --strict
```

| Check on demo page | Expected |
|---|---|
| `!!! note` | Colored box |
| `??? question` | Click to expand |
| `=== "Linux"` | Tabs; same labels switch together |
| Code block | Title, line numbers, highlighted lines, copy button |
| `# (1)!` | Clickable ⊕ annotation |
| ```` ```mermaid ```` | Diagram, not code |
| `- [x]` | Checkbox |
| `:material-aws:` | Icon |

Verify existing notes unchanged: no accidental highlight from `==`, `~~`, `^^`, `++` in plain text.

```bash
grep -rnE '\^\^|==|~~|\+\+' docs --include=*.md     # review hits outside code
```

### 6. Commit

```bash
git add -A
git commit -m "chore: enable markdown extensions and code features"
```

### Skipped on purpose

| Extension | Why |
|---|---|
| `pymdownx.snippets` | `--8<--` triggers even inside code examples |
| `pymdownx.arithmatex` | Needs MathJax JS. Add when math needed |
| `pymdownx.betterem`, `smartsymbols` | Low value |

### Gotchas

| Problem | Fix |
|---|---|
| Content inside `!!!` / `===` not in box | Indent 4 spaces, blank line after title line |
| Mermaid shows as code | `custom_fences` must sit under `pymdownx.superfences` |
| Tabs look unstyled | `alternate_style: true` missing |
| `hl_lines` not highlighted | `line_spans: __span` missing |
| Icons show as `:material-x:` | Wrong name or emoji extension missing |
| Change not visible | Restart `mkdocs serve` |

## Phase 5: Homepage + about

Goal: homepage = dashboard, one click to every category. About page explains site.

### 1. Homepage `docs/index.md`

Front matter: full width, no sidebars.

```yaml
---
hide:
  - navigation
  - toc
---
```

Category grid (one card per `docs/` folder):

```markdown
<div class="grid cards" markdown>

-   :material-cloud-outline:{ .lg .middle } **Cloud**

    ---

    Cloud models, service mapping.

    [AWS](cloud/aws/index.md) · [Azure](cloud/azure/index.md)

    [:octicons-arrow-right-24: Open](cloud/index.md)

</div>
```

Quick-link buttons:

```markdown
[:material-git: Git](tools/git/cheat-sheet.md){ .md-button }
```

Why: `grid cards` + `md_in_html` + `attr_list` + `emoji` (Phase 4) = dashboard with zero CSS.
Rule: blank line after `<div ... markdown>` and before `</div>`, 4-space indent inside cards.

Find icon names:

```bash
ls .venv/lib/python3*/site-packages/material/templates/.icons/material/ | grep cloud
```

### 2. About page `docs/about.md`

Sections: Purpose · Stack · Structure · How notes are written · Contact.

### 3. Branding in `mkdocs.yml`

```yaml
theme:
  icon:
    logo: material/book-open-page-variant   # header logo
  favicon: assets/favicon.svg               # browser tab icon

extra:
  social:
    - icon: fontawesome/brands/github
      link: https://github.com/<user>
      name: GitHub
```

Favicon from Material icon, colored:

```bash
mkdir -p docs/assets
sed 's/<path /<path fill="#3f51b5" /' \
  .venv/lib/python3*/site-packages/material/templates/.icons/material/book-open-page-variant.svg \
  > docs/assets/favicon.svg
```

Why fill: icon SVGs have no color → invisible on dark browser tabs.

### 4. Nav: About under Home tab

```yaml
nav:
  - Home:
      - index.md
      - About: about.md
```

Why: keeps rule one tab per `docs/` folder. Root pages live under Home.

### 5. Check

```bash
mkdocs serve
mkdocs build --strict
```

| Check | Expected |
|---|---|
| Homepage | No sidebars, 9 cards, 5 buttons |
| Card links | Open topic / category |
| Browser DevTools phone view | Cards stack in 1 column |
| Light + dark | Cards readable in both |
| Header | Book logo; tab icon = favicon |
| Footer | GitHub icon |

### 6. Commit

```bash
git add -A
git commit -m "docs: add homepage dashboard and about page"
```

## Phase 6: Tags + related links

Goal: find notes across categories. Tag chips on pages, tag index, cross-links.
Content polish (fill stubs, split big files, references) = ongoing, outside this phase.

### 1. Enable tags plugin with allowed list

```yaml
plugins:
  - search
  - tags:
      tags_allowed:          # typo → build error
        - cheat-sheet        # page type
        - notes
        - guide
        - cloud              # category = docs/ folder
        - python             # topic = topic folder
        # ...
```

Why `tags_allowed`: `pyhton` instead of `python` fails build: `Tags not in allow list: pyhton`. Keeps tags consistent.

### 2. Tag index page `docs/tags.md`

```markdown
# Tags

<!-- material/tags -->
```

Marker auto-lists every tag + its pages. Add to nav under Home:

```yaml
nav:
  - Home:
      - index.md
      - About: about.md
      - Tags: tags.md
```

### 3. Tag pages

Front matter, very top of file:

```yaml
---
tags:
  - cheat-sheet      # 1 page type
  - databases        # 1 category
  - postgresql       # 1–3 topics
  - sql
---
```

- `index.md` pages: no tags.
- Full rules: [Conventions → Tags](../../about/conventions.md#tags).

### 4. Related links

End of every cheat sheet:

```markdown
## Related

- [SQL](../sql/cheat-sheet.md)
- [Backend](../../backend/cheat-sheet.md)
```

Siblings first, then cross-category.

### 5. Templates

Add `tags` front matter + `## Related` to every skeleton in [Note templates](../../about/note-templates.md).

### 6. Check

```bash
mkdocs serve
mkdocs build --strict
```

| Check | Expected |
|---|---|
| Tagged page top | Tag chips |
| Click chip | Opens Tags page at that tag |
| Tags page | Every tag + pages |
| Bottom of cheat sheet | Related links work |
| Fake tag `pyhton` | Build error |

### 7. Commit

```bash
git add -A
git commit -m "docs: add tags plugin, tag index, related links"
```

### Add new topic (updated flow)

```bash
mkdir -p docs/<category>/<topic>
# 1. index.md + cheat-sheet.md (tags front matter + ## Related)
# 2. add topic tag to tags_allowed in mkdocs.yml
# 3. add pages to nav
mkdocs build --strict
```

## Phase 7: Deploy to GitHub Pages

Goal: push to `main` → site rebuilds and goes live automatically.
URL pattern: `https://<user>.github.io/<repo>/`.

### 1. Pre-publish check (public repo = everything readable, incl. history)

```bash
git log --all --format='%ae' | sort | uniq -c          # author emails become public
git log --all -p | grep -nE 'AKIA[0-9A-Z]{16}|ghp_|github_pat_|PRIVATE KEY|sk-[A-Za-z0-9]{20,}'
git ls-files                                           # every tracked file goes public
```

Secret found in history → rotate it first. Deleting file does not remove it from history.

### 2. Add site + repo config to `mkdocs.yml`

```yaml
site_url: https://<user>.github.io/<repo>/     # canonical links, sitemap
repo_url: https://github.com/<user>/<repo>     # GitHub link in header
repo_name: <user>/<repo>
edit_uri: edit/main/docs/                      # "edit this page" target

theme:
  icon:
    repo: fontawesome/brands/github
  features:
    - content.action.edit                      # pencil icon on each page
```

### 3. Add workflow `.github/workflows/deploy.yml`

```yaml
name: Deploy docs
on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: true

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements.txt
      - run: pip install -r requirements.txt
      - run: mkdocs build --strict
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with:
          path: site
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

| Part | Why |
|---|---|
| `on: push: main` | Deploy only from published branch |
| `workflow_dispatch` | Manual "Run workflow" button |
| `permissions` | Minimum needed: Pages write + OIDC token |
| `concurrency` | New push cancels older deploy |
| `--strict` | Broken link / bad tag = no deploy |
| `upload-pages-artifact` → `deploy-pages` | Official Pages flow, no `gh-pages` branch |

Phase 8 adds `fetch-depth: 0` and pins every action to a commit SHA. See Phase 8, steps 1 and 5.

### 4. GitHub settings (browser, one time)

1. Repo → **Settings → General → Danger Zone → Change visibility → Public**.
2. Repo → **Settings → Pages → Build and deployment → Source: GitHub Actions**.

### 5. Push and watch

```bash
mkdocs build --strict                  # local check first
git add -A
git commit -m "ci: deploy docs to github pages"
git push origin main
```

Repo → **Actions** tab → "Deploy docs" run → green → open URL from deploy job.

### 6. Check live site

| Check | Expected |
|---|---|
| URL opens | Homepage dashboard |
| Assets | Favicon, logo, icons load (no 404) |
| Header right | GitHub repo link + stars/forks |
| Page top right | Pencil icon → GitHub editor |
| Search | Works |
| Phone | Layout OK |

### Troubleshooting

| Problem | Fix |
|---|---|
| `Get Pages site failed` / 404 on deploy | Settings → Pages → Source must be **GitHub Actions** |
| Build job red at `mkdocs build --strict` | Run same command locally, fix warning |
| Site loads without CSS / broken links | Wrong `site_url`; must end with `/<repo>/` |
| Deploy blocked: environment protection | Settings → Environments → github-pages → allow `main` |
| Old content shown | Hard refresh `Ctrl+Shift+R`; Pages CDN takes ~1 min |
| Workflow not triggered | Pushed to `dev`, not `main` |

### Branch flow from now on

```bash
git switch dev            # work here
# edit, mkdocs serve, commit
git switch main && git merge dev && git push   # publish
```

## Phase 8: Extras

Optional polish. Each step: change, `mkdocs build --strict`, check.

### 1. Last-updated date

Plugin reads `git log` per `.md` file at build time. Material shows date at page bottom.

```bash
pip install mkdocs-git-revision-date-localized-plugin
```

```yaml
# mkdocs.yml → plugins:
  - git-revision-date-localized:
      type: timeago                # "3 days ago"; or: date, datetime
      enable_creation_date: true   # also "Created" date
      fallback_to_build_date: true # no git history → build date
      strict: false                # uncommitted page: no warning, --strict passes
```

```yaml
# deploy.yml → checkout step
- uses: actions/checkout@<sha> # v4.4.0
  with:
    fetch-depth: 0     # default 1 = last commit only → every page same date
```

Check: `mkdocs serve` → bottom of any page → "Last update".

### 2. Redirects

GitHub Pages = static files, no server redirects. Plugin writes small HTML file at old path → forwards to new page.

```bash
pip install mkdocs-redirects
```

```yaml
# mkdocs.yml → plugins:
  - redirects:
      redirect_maps: {}            # empty until first rename
        # old/path.md: new/path.md
```

Rule: only list old paths that no longer exist. Flow: Conventions → Moving and renaming.

Check: add test entry, build, open `site/<old-path>/index.html` → `url=` points to new page. Remove test entry.

### 3. Custom CSS

File: `docs/stylesheets/extra.css`. Loaded after Material.

```yaml
# mkdocs.yml
extra_css:
  - stylesheets/extra.css
```

```css
.md-grid { max-width: 1440px; }                        /* wider content */
.md-typeset table:not([class]) { font-size: 0.75rem; } /* compact tables */
.md-typeset .grid.cards > ul > li:hover { transform: translateY(-2px); }
```

Check: `mkdocs serve` → reload. Material colors: override CSS variables (`--md-primary-fg-color`).

### 4. Pin requirements + Dependabot

Pin exact versions = reproducible builds. Get current versions:

```bash
pip freeze | grep -iE '^mkdocs'
```

```text
# requirements.txt
mkdocs==1.6.1
mkdocs-material==9.7.7
mkdocs-git-revision-date-localized-plugin==1.7.3
mkdocs-redirects==1.2.3
```

File: `.github/dependabot.yml`. GitHub reads it from default branch (`main`). Weekly PRs for outdated versions. Merge PR → deploy build runs `--strict` → bad update caught.

```yaml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: "/"
    schedule: { interval: weekly }
  - package-ecosystem: pip
    directory: "/"
    schedule: { interval: weekly }
    ignore:
      - dependency-name: "mkdocs"
        update-types: ["version-update:semver-major"]   # MkDocs 2.0 breaks plugins
```

Check (after push): Repo → **Insights → Dependency graph → Dependabot**.

### 5. Pin action SHAs

Tag (`@v4`) can be moved by action owner or attacker. Commit SHA cannot. Workflow has `pages: write` + `id-token: write` → worth pinning.

```bash
# commit SHA for a tag (no gh needed)
git ls-remote https://github.com/actions/checkout 'refs/tags/v4.*' | sort -t/ -k3 -V | tail -1
```

```yaml
- uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4.4.0
```

Keep `# vX.Y.Z` comment: Dependabot updates SHA + comment together.

Annotated tag: `git ls-remote` shows extra `^{}` line. Use SHA on `^{}` line (commit, not tag object).

### Skipped on purpose

| Item | Why skipped |
|---|---|
| `glightbox` (image zoom) | No images yet. Add with first diagrams |
| `blog` | Reference notes, not posts |
| `social` cards | Needs Cairo libs in CI, slower builds |
| `offline` | Conflicts with `navigation.instant`; site is hosted |
| Custom domain | No domain. Steps: DNS `CNAME notes → <user>.github.io`, Settings → Pages → Custom domain, Enforce HTTPS, update `site_url` |

### 6. Commit

```bash
mkdocs build --strict
git add -A
git commit -m "build: add date and redirect plugins, css, dependabot, pin actions"
git switch main && git merge dev && git push
```

---

## Daily workflow

```bash
source .venv/bin/activate
mkdocs serve                       # edit notes, watch browser
mkdocs build --strict              # check before commit
git add -A
git commit -m "docs: <topic>"
git push                           # Phase 7+: auto-deploys
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `ensurepip is not available` | `sudo apt install python3-venv` |
| `mkdocs: command not found` | Activate venv: `source .venv/bin/activate` |
| Home page 404 | Create `docs/index.md` |
| `.sh` / `.cmd` note missing | Rename to `.md`, wrap content in code fence |
| `has no git logs, using current timestamp` | Page not committed yet. Commit it, or keep `strict: false` on plugin |
| Every page shows same "Last update" in CI | Checkout needs `fetch-depth: 0` |
| MkDocs 2.0 notice in build output | Info only, not a warning. Silence: `DISABLE_MKDOCS_2_WARNING=true` |
| Notes show as giant headings | Wrap script content in ```` ```bash ```` fence |
| `WARNING ... contains a link ... not found` | Fix relative path; check with `mkdocs build --strict` |
| `[Errno 98] Address already in use` | Other `mkdocs serve` running; stop it or use `-a 127.0.0.1:8001` |
| MkDocs 2.0 warning banner | Pin `mkdocs>=1.6,<2` in `requirements.txt` |
| Case rename ignored (Windows/macOS) | Two-step `git mv` through temp name |
