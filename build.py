#!/usr/bin/env python3
"""Build the static research portfolio from editable project and blog content."""

from datetime import date
from html import escape
from pathlib import Path
from shutil import copy2, rmtree
import json
import re

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
PROJECTS = json.loads((ROOT / "content/projects.json").read_text(encoding="utf-8"))
CV_NAME = "Aviral_Vishesh_Goel_CV.pdf"


def e(value):
    return escape(str(value), quote=True)


def inline(text):
    # Escape first, then allow simple safe Markdown links and inline code.
    value = e(text)
    value = re.sub(r"`([^`]+)`", r"<code>\1</code>", value)
    def link(match):
        label, url = match.group(1), match.group(2)
        if not (url.startswith(("https://", "http://")) or (url.startswith("/") and not url.startswith("//"))):
            return match.group(0)
        return f'<a href="{e(url)}" rel="noopener noreferrer">{label}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, value)


def markdown(lines):
    out, paragraph, in_list, code = [], [], False, False
    def flush():
        nonlocal paragraph, in_list
        if paragraph:
            out.append("<p>" + inline(" ".join(paragraph)) + "</p>")
            paragraph = []
        if in_list:
            out.append("</ul>")
            in_list = False
    for line in lines:
        if line.startswith("```"):
            flush()
            out.append("</code></pre>" if code else "<pre><code>")
            code = not code
        elif code:
            out.append(e(line) + "\n")
        elif not line.strip():
            flush()
        elif line.startswith("## ") or line.startswith("### "):
            flush()
            level = 3 if line.startswith("### ") else 2
            out.append(f"<h{level}>{inline(line[level+1:])}</h{level}>")
        elif line.startswith("- "):
            if paragraph:
                flush()
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append("<li>" + inline(line[2:]) + "</li>")
        else:
            if in_list:
                flush()
            paragraph.append(line.strip())
    flush()
    if code:
        out.append("</code></pre>")
    return "\n".join(out)


def read_posts():
    posts = []
    for file in sorted((ROOT / "content/posts").glob("*.md")):
        if file.name.startswith("_") or file.name == "README.md":
            continue
        lines = file.read_text(encoding="utf-8").splitlines()
        meta, offset = {}, 0
        for offset, line in enumerate(lines):
            if not line.strip():
                break
            key, sep, value = line.partition(":")
            if sep:
                meta[key.lower()] = value.strip()
        missing = {"title", "date", "summary"} - meta.keys()
        if missing:
            raise ValueError(f"{file.name}: missing {', '.join(sorted(missing))}")
        date.fromisoformat(meta["date"])
        posts.append({**meta, "slug": file.stem, "body": markdown(lines[offset + 1:])})
    return sorted(posts, key=lambda post: post["date"], reverse=True)


def write(relative, content):
    target = DIST / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def build():
    slugs = [p["slug"] for p in PROJECTS]
    if len(slugs) != len(set(slugs)):
        raise ValueError("Project slugs must be unique")
    posts = read_posts()
    if DIST.exists():
        rmtree(DIST)
    (DIST / "assets").mkdir(parents=True)
    copy2(ROOT / "assets/style.css", DIST / "assets/style.css")
    copy2(ROOT / "assets/traffic.js", DIST / "assets/traffic.js")
    copy2(ROOT / "assets" / CV_NAME, DIST / "assets" / CV_NAME)
    copy2(ROOT / "assets/aviral-portrait.webp", DIST / "assets/aviral-portrait.webp")
    notes = ROOT / "assets/notes"
    (DIST / "assets/notes").mkdir(parents=True)
    for file in notes.iterdir():
        if file.is_file() and file.suffix.lower() in {".pdf", ".zip"}:
            copy2(file, DIST / "assets/notes" / file.name)
    (DIST / "assets/reports").mkdir()
    for project in PROJECTS:
        if "report" in project:
            copy2(ROOT / "assets/reports" / project["report"]["file"], DIST / "assets/reports")
    write("index.html", home(posts))
    print(f"Built one page with {len(PROJECTS)} research projects, {len(posts)} blog posts, and 5 notes in {DIST}")


from simple_layout import home


if __name__ == "__main__":
    build()
