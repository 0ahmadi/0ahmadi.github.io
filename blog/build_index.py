#!/usr/bin/env python3
"""Build blog/posts.json from the front matter of blog/posts/*.md.

Usage (from the repo root):  python3 blog/build_index.py

Front matter example (top of each post):

    ---
    title: My post title
    date: 2026-12-13
    summary: One sentence shown on the blog page.
    tags: [neuroscience, python]
    dir: rtl          # optional, for right-to-left (Persian) posts
    draft: true       # optional, hides the post from the list (the direct link still works)
    ---

The GitHub Pages workflow runs this script on every deploy, so you only need to run it
yourself if you want to preview the site locally.
"""
import json
import re
import sys
from pathlib import Path

BLOG_DIR = Path(__file__).resolve().parent
POSTS_DIR = BLOG_DIR / "posts"
OUT_FILE = BLOG_DIR / "posts.json"

SLUG_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FRONT_RE = re.compile(r"^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", re.S)
KV_RE = re.compile(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$")


def unquote(s):
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        return s[1:-1]
    return s


def parse_front_matter(text):
    text = text.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n")
    m = FRONT_RE.match(text)
    meta = {}
    if m:
        for line in m.group(1).split("\n"):
            kv = KV_RE.match(line)
            if kv:
                meta[kv.group(1).lower()] = unquote(kv.group(2).strip())
    return meta


def parse_tags(value):
    if not value:
        return []
    value = value.strip()
    if value.startswith("["):
        value = value[1:]
    if value.endswith("]"):
        value = value[:-1]
    return [unquote(t.strip()) for t in value.split(",") if t.strip()]


def main():
    posts = []
    errors = []

    for path in sorted(POSTS_DIR.glob("*.md")):
        slug = path.stem
        meta = parse_front_matter(path.read_text(encoding="utf-8"))

        if not SLUG_RE.match(slug):
            errors.append(f"{path.name}: file name must use only letters, digits, '-' and '_'")
            continue
        if not meta.get("title"):
            errors.append(f"{path.name}: missing 'title' in the front matter")
            continue
        if not DATE_RE.match(meta.get("date", "")):
            errors.append(f"{path.name}: 'date' must look like 2026-12-13")
            continue
        if meta.get("draft", "").lower() in ("true", "yes", "1"):
            print(f"skipping draft: {path.name}")
            continue

        entry = {"slug": slug, "title": meta["title"], "date": meta["date"]}
        if meta.get("summary"):
            entry["summary"] = meta["summary"]
        tags = parse_tags(meta.get("tags", ""))
        if tags:
            entry["tags"] = tags
        posts.append(entry)

    if errors:
        print("Problems found:", file=sys.stderr)
        for e in errors:
            print("  - " + e, file=sys.stderr)
        sys.exit(1)

    posts.sort(key=lambda p: (p["date"], p["slug"]), reverse=True)
    OUT_FILE.write_text(
        json.dumps(posts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"wrote {OUT_FILE.relative_to(BLOG_DIR.parent)} with {len(posts)} post(s)")


if __name__ == "__main__":
    main()
