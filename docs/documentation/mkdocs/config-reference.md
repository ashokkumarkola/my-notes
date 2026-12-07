---
tags:
  - guide
  - documentation
  - mkdocs
---

# mkdocs.yml Reference

Every `mkdocs.yml` key used in this site, one line each. Status: **Active** = in config now, **Phase N** = added in that phase.

Official reference: [MkDocs config](https://www.mkdocs.org/user-guide/configuration/) · [Material setup](https://squidfunk.github.io/mkdocs-material/setup/)

## Current config

Source of truth: `mkdocs.yml` in repo root. Not copied here, so it never goes stale. Phase 3 keys active: site info, theme, palette, features, `search`, `validation`, `nav`.

```bash
cat mkdocs.yml        # view full current config
```

---

## Site info

| Key | Purpose | Status |
|---|---|---|
| `site_name` | Title in header and browser tab | Active |
| `site_description` | Meta description for search engines | Active |
| `site_author` | Meta author | Active |
| `site_url` | Final public URL. Needed for sitemap, canonical links | Active |
| `copyright` | Footer text | Active |

## Repository

| Key | Purpose | Status |
|---|---|---|
| `repo_url` | GitHub link + icon in header | Active |
| `repo_name` | Label next to repo icon | Active |
| `edit_uri` | "Edit this page" target, e.g. `edit/main/docs/` | Active |

## Build

| Key | Purpose | Status |
|---|---|---|
| `docs_dir` | Source folder. Default `docs` | Active |
| `site_dir` | Output folder. Default `site` | Default |
| `exclude_docs` | Files in `docs/` to skip, gitignore syntax | As needed |
| `not_in_nav` | Pages built but hidden from nav, no warning | As needed |
| `validation` | Warning level for links, nav, anchors | Active |

## Navigation

| Key | Purpose | Status |
|---|---|---|
| `nav` | Explicit menu order. Omit = auto from folders | Active |

```yaml
nav:
  - Home: index.md
  - Cloud:                    # top tab
      - cloud/index.md        # section landing (needs navigation.indexes)
      - AWS: cloud/aws/index.md
```

Paths are relative to `docs_dir`. Every path must exist.

## Theme

| Key | Purpose | Status |
|---|---|---|
| `theme.name` | `material` | Active |
| `theme.language` | UI language, e.g. `en` | Active |
| `theme.palette` | Colors, light/dark toggle | Active |
| `theme.font.text` / `.code` | Google Fonts names, or `false` to disable | Active |
| `theme.logo` / `theme.icon.logo` | Header logo image or icon | Active |
| `theme.favicon` | Browser tab icon | Active |
| `theme.icon.repo` | Repo icon in header | Active |
| `theme.features` | UI behaviours, see below | Active |

### Light/dark toggle

```yaml
theme:
  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      primary: indigo
      accent: indigo
      toggle:
        icon: material/brightness-7
        name: Switch to dark mode
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      primary: indigo
      accent: indigo
      toggle:
        icon: material/brightness-4
        name: Switch to light mode
```

### Features

| Feature | Effect | Status |
|---|---|---|
| `navigation.tabs` | Top-level sections as header tabs | Active |
| `navigation.tabs.sticky` | Tabs stay visible on scroll | Active |
| `navigation.sections` | Sidebar groups rendered as headings | Active |
| `navigation.expand` | Sidebar groups expanded by default | Optional |
| `navigation.indexes` | Folder `index.md` becomes clickable section title | Active |
| `navigation.path` | Breadcrumbs above title | Active |
| `navigation.top` | Back-to-top button | Active |
| `navigation.footer` | Previous/next links at page bottom | Active |
| `navigation.instant` | SPA-style fast page loads | Active |
| `navigation.tracking` | URL updates with current heading | Active |
| `toc.follow` | Right TOC scrolls to active heading | Active |
| `toc.integrate` | TOC inside left sidebar instead of right | Optional |
| `search.suggest` | Autocomplete in search | Active |
| `search.highlight` | Highlight search terms on result page | Active |
| `search.share` | Share-search-link button | Optional |
| `header.autohide` | Hide header on scroll down | Optional |
| `content.code.copy` | Copy button on code blocks | Active |
| `content.code.annotate` | Code annotations `# (1)!` | Active |
| `content.tabs.link` | All tabs with same label switch together | Active |
| `content.tooltips` | Styled tooltips | Active |
| `content.action.edit` | "Edit this page" button | Active |

## Markdown extensions

Full list with what each enables: [Format Guide → Extension checklist](format-guide.md#extension-checklist). Active since Phase 4. Full block: `mkdocs.yml`.

Key options used:

| Option | Effect |
|---|---|
| `toc.permalink: true` | ¶ link on each heading |
| `pymdownx.highlight.anchor_linenums` | Line numbers become links |
| `pymdownx.highlight.line_spans: __span` | Needed for `hl_lines` highlight |
| `pymdownx.tabbed.alternate_style: true` | Required by Material tabs style |
| `pymdownx.tasklist.custom_checkbox: true` | Styled checkboxes |
| `pymdownx.emoji` index + generator | Material icons `:material-aws:` |
| `superfences.custom_fences` mermaid | ```` ```mermaid ```` renders diagrams |

```yaml
markdown_extensions:
  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
```

## Plugins

Listing `plugins:` replaces defaults. Always include `search` again.

| Plugin | Purpose | Package | Status |
|---|---|---|---|
| `search` | Full-text search | built-in | Active |
| `tags` | Tag chips + index page; `tags_allowed` rejects typos | built into Material | Active |
| `offline` | Site works from file system | built into Material | Skipped (conflicts with `navigation.instant`) |
| `git-revision-date-localized` | "Last update" date from git; CI needs `fetch-depth: 0` | `mkdocs-git-revision-date-localized-plugin` | Active |
| `redirects` | Old URL → new URL after renames (`redirect_maps`) | `mkdocs-redirects` | Active |

Plugins with own package → add to `requirements.txt` with exact version (`==`).

## Extra

| Key | Purpose | Status |
|---|---|---|
| `extra.social` | Footer social icons + links | Active |
| `extra.generator` | `false` hides "Made with Material" | Optional |
| `extra_css` | Custom CSS files under `docs/` (`stylesheets/extra.css`) | Active |
| `extra_javascript` | Custom JS files under `docs/` | As needed |

---

## Gotchas

| Problem | Fix |
|---|---|
| VS Code flags `!!python/name:` as error | Add to VS Code `settings.json`: `"yaml.customTags": ["!!python/name:pymdownx.superfences.fence_code_format", "!!python/name:material.extensions.emoji.twemoji", "!!python/name:material.extensions.emoji.to_svg"]` |
| Indentation error | YAML = spaces only, 2 per level, never tabs |
| Search disappeared | Added `plugins:` without `- search` |
| `nav` page missing warning | Path wrong or file not created yet |
| Config change not applied | Restart `mkdocs serve` after editing `mkdocs.yml` if reload misses it |
