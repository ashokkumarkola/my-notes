#!/usr/bin/env python3
"""Move notes into the new structure, fix relative links, update mkdocs.yml.

Usage (from the repo root):
    python3 restructure/migrate.py            # dry run: prints every change, touches nothing
    python3 restructure/migrate.py --apply    # does it (needs a clean git tree, not on main)

What --apply does:
  1. `git mv` each file listed as `move` in moves.tsv (history is kept).
  2. `git rm` the 3 link-only landing pages of dissolved categories.
     They stay on main and in the backup tag until you merge.
  3. Creates new landing pages (`stub`).
  4. Rewrites relative .md links in every page so they point at the new paths.
  5. Replaces the nav: block in mkdocs.yml with restructure/nav.yml and fills
     redirects so old published URLs keep working.
  6. Removes folders under docs/ that are now empty (rmdir only; never a non-empty one).
It never deletes note content and never commits.
"""
import argparse
import posixpath
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DOCS = ROOT / "docs"
MKDOCS = ROOT / "mkdocs.yml"

INLINE_LINK = re.compile(r"(\]\()([^)\s]+?\.md)(#[^)\s]*)?(?=[)\s])")
REF_LINK = re.compile(r"^(\s*\[[^\]]+\]:\s*)(\S+?\.md)(#\S*)?", re.M)


def die(msg):
    sys.exit(f"ERROR: {msg}")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout


def load_plan():
    moves, removes, aliases, stubs = {}, {}, {}, {}
    for n, raw in enumerate((HERE / "moves.tsv").read_text().splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(maxsplit=2)
        if len(parts) != 3:
            die(f"moves.tsv line {n}: expected 3 fields: {raw!r}")
        kind, a, b = parts
        table = {"move": moves, "remove": removes, "alias": aliases, "stub": stubs}.get(kind)
        if table is None:
            die(f"moves.tsv line {n}: unknown kind {kind!r}")
        if a in table:
            die(f"moves.tsv line {n}: {a} listed twice")
        table[a] = b
    return moves, removes, aliases, stubs


def all_docs():
    return {p.relative_to(DOCS).as_posix() for p in DOCS.rglob("*.md")}


def validate(moves, removes, aliases, stubs, existing):
    errors = []
    for old, new in moves.items():
        if old not in existing:
            errors.append(f"move: source missing: {old}")
        if new in existing:
            errors.append(f"move: target already exists: {new}")
    targets = list(moves.values()) + list(stubs)
    dupes = {t for t in targets if targets.count(t) > 1}
    errors += [f"two entries create {t}" for t in dupes]
    for old in removes:
        if old not in existing:
            errors.append(f"remove: missing: {old}")
    for old, new in aliases.items():
        if old in existing:
            errors.append(f"alias: {old} still exists (commit the ide/ -> editors/ move first)")
        if new not in existing:
            errors.append(f"alias: target missing: {new}")
    for new in stubs:
        if new in existing:
            errors.append(f"stub: already exists: {new}")
    final = (existing - set(moves) - set(removes)) | set(moves.values()) | set(stubs)
    for old, target in removes.items():
        if target not in final:
            errors.append(f"remove: redirect target {target} will not exist")
    if errors:
        die("plan is invalid:\n  " + "\n  ".join(errors))
    return final


def url_of(path):
    stem = path[:-3]
    if stem == "index":
        return ""
    if stem.endswith("/index"):
        return stem[: -len("index")]
    return stem + "/"


def rewrite_links(text, src_old, src_new, old_paths, mapping, report):
    def fix(prefix, target, anchor):
        if "://" in target or target.startswith(("/", "mailto:")):
            return None
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(src_old), target))
        if resolved not in old_paths:
            report.append(f"  unresolved (left as is): {src_new}: {target}")
            return None
        new_target = mapping.get(resolved, resolved)
        rel = posixpath.relpath(new_target, posixpath.dirname(src_new) or ".")
        if rel == target:
            return None
        return prefix + rel + (anchor or "")

    def sub(m):
        out = fix(m.group(1), m.group(2), m.group(3))
        return out if out is not None else m.group(0)

    return REF_LINK.sub(sub, INLINE_LINK.sub(sub, text))


def published_paths():
    text = MKDOCS.read_text()
    nav = text[text.index("\nnav:"):]
    return set(re.findall(r"([\w./-]+\.md)", nav))


def new_mkdocs_text(redirects):
    text = MKDOCS.read_text()
    if "\nnav:" not in text:
        die("mkdocs.yml has no top-level nav:")
    text = text[: text.index("\nnav:") + 1] + (HERE / "nav.yml").read_text()
    block = "redirect_maps:\n" + "".join(
        f"        {old}: {new}\n" for old, new in sorted(redirects.items()))
    old_block = re.compile(r"redirect_maps: \{\}\n(\s*# old/path\.md: new/path\.md\n)?")
    if not old_block.search(text):
        die("mkdocs.yml: could not find 'redirect_maps: {}' to fill in")
    return old_block.sub(lambda _: block, text, count=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="make the changes (default: dry run)")
    ap.add_argument("--allow-dirty", action="store_true",
                    help="allow uncommitted changes (back up first; verification is harder)")
    args = ap.parse_args()

    moves, removes, aliases, stubs = load_plan()
    existing = all_docs()
    final = validate(moves, removes, aliases, stubs, existing)

    mapping = {**moves, **removes, **aliases}
    old_paths = existing | set(aliases)
    published = published_paths()
    redirects = {old: new for old, new in mapping.items()
                 if old in published and url_of(old) != url_of(new)}

    new_text = new_mkdocs_text(redirects)
    nav_paths = set(re.findall(r"([\w./-]+\.md)", (HERE / "nav.yml").read_text()))
    missing = final - nav_paths
    extra = nav_paths - final
    if missing or extra:
        die(f"nav.yml does not match the new tree.\n  not in nav: {sorted(missing)}"
            f"\n  in nav but no file: {sorted(extra)}")

    if args.apply:
        if not args.allow_dirty and git("status", "--porcelain").strip():
            die("git tree is not clean. Commit or stash first (see PLAN.md step 1).")
        if git("rev-parse", "--abbrev-ref", "HEAD").strip() in ("main", "master"):
            die("you are on main. Create the migration branch first (see PLAN.md step 1).")

    print("== Moves")
    for old, new in moves.items():
        print(f"  {old}  ->  {new}")
    print("== Removed landing pages (redirected)")
    for old, new in removes.items():
        print(f"  {old}  ->  {new}")
    print("== New landing pages")
    for new, title in stubs.items():
        print(f"  {new}  ({title})")

    # Move files first, then rewrite links in their new location.
    if args.apply:
        for old, new in moves.items():
            (DOCS / new).parent.mkdir(parents=True, exist_ok=True)
            git("mv", f"docs/{old}", f"docs/{new}")
        for old in removes:
            git("rm", "-q", f"docs/{old}")
        for new, title in stubs.items():
            (DOCS / new).parent.mkdir(parents=True, exist_ok=True)
            (DOCS / new).write_text(
                f"# {title}\n\n| Section | Content |\n|---|---|\n")

    print("== Link changes")
    report, changed = [], 0
    reverse = {new: old for old, new in moves.items()}
    for src_new in sorted(final - set(stubs)):
        src_old = reverse.get(src_new, src_new)
        path = DOCS / (src_new if args.apply else src_old)
        before = path.read_text()
        after = rewrite_links(before, src_old, src_new, old_paths, mapping, report)
        if after != before:
            changed += 1
            for a, b in zip(before.splitlines(), after.splitlines()):
                if a != b:
                    print(f"  {src_new}:\n    - {a.strip()}\n    + {b.strip()}")
            if args.apply:
                path.write_text(after)
    print(f"  {changed} file(s) with link changes")
    if report:
        print("== Links that did not resolve before the move either (fix by hand)")
        print("\n".join(report))

    print("== Redirects (old published URL -> new page)")
    for old, new in sorted(redirects.items()):
        print(f"  {old}: {new}")

    if args.apply:
        MKDOCS.write_text(new_text)
        for d in sorted(DOCS.rglob("*"), key=lambda p: -len(p.parts)):
            if d.is_dir() and not any(d.iterdir()):
                d.rmdir()
                print(f"  removed empty folder docs/{d.relative_to(DOCS).as_posix()}")
        print("\nDone. Next: mkdocs build --strict, then review `git status` (PLAN.md step 4).")
    else:
        print("\nDry run only. Nothing changed. Re-run with --apply.")


if __name__ == "__main__":
    main()
