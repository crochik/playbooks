"""Quick checks a pull request can run without the app's own checker.

Prints each problem as `path: message` and exits 1 if there are any.
"""
import os
import re
import sys

MAX_BYTES = 1024 * 1024
MAX_LESSON_BYTES = 256 * 1024
ID = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
FILE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*(/[A-Za-z0-9][A-Za-z0-9._-]*)*$")
LINK = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")

problems = []


def front_matter(text):
    """The front matter's top-level `key: value` lines, as a dict."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    values = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z_]+):\s*(.*?)\s*(#.*)?$", line)
        if m:
            values[m.group(1)] = m.group(2).strip("\"'")
    return values


def resolve(target, frm):
    """The book path [target] points at from the file [frm], or None."""
    if target.startswith("#") or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
        return None
    target = target.split("#")[0].split("?")[0]
    parts = [] if target.startswith("/") else frm.split("/")[:-1]
    for s in target.split("/"):
        if s in ("", "."):
            continue
        if s == "..":
            if not parts:
                return ".."
            parts.pop()
        else:
            parts.append(s)
    return "/".join(parts)


def links(text):
    fenced = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        if not fenced:
            for m in LINK.finditer(line):
                yield m.group(1)


for old in ("playbooks", "lessons"):
    if os.path.isdir(old):
        problems.append(f"{old}/: everything now goes in a book under books/ (see FORMAT.md).")

if os.path.isdir("books"):
    for book in sorted(os.listdir("books")):
        folder = f"books/{book}"
        if book.startswith(".") or not os.path.isdir(folder):
            continue
        if not ID.match(book):
            problems.append(f"{folder}: folder names are lower case letters, digits, dots and dashes.")
        files = []
        for root, dirs, names in os.walk(folder):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            for name in names:
                if name.startswith("."):
                    continue
                rel = os.path.relpath(os.path.join(root, name), folder).replace(os.sep, "/")
                if not rel.startswith("eval/"):
                    files.append(rel)
        have = set(files)
        cover = f"{folder}/COVER.md"
        if "COVER.md" not in have:
            problems.append(f"{folder}: a book needs a COVER.md.")
        else:
            with open(cover, encoding="utf-8") as f:
                fm = front_matter(f.read()) or {}
            if not fm.get("author"):
                problems.append(f"{cover}: put your name in author:.")
            with open(cover, encoding="utf-8") as f:
                head = f.read().split("\n---", 1)[0]
            for line in head.splitlines()[1:]:
                # The app reads front matter as YAML: a plain value can't hold ": ".
                m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
                if m and ": " in m.group(2) and not m.group(2).startswith(("'", '"')):
                    problems.append(f"{cover}: put quotes around the {m.group(1)}: value, it has \": \" in it.")
            if fm.get("image") and resolve(fm["image"], "COVER.md") not in have:
                problems.append(f"{cover}: the image {fm['image']} is not in the book.")
        for rel in files:
            path = f"{folder}/{rel}"
            if not FILE.match(rel) or "~" in rel:
                problems.append(f"{path}: file names are letters, digits, dots and dashes.")
            size = os.path.getsize(path)
            limit = MAX_LESSON_BYTES if rel.startswith("lessons/") else MAX_BYTES
            if size > limit:
                problems.append(f"{path}: over {limit // 1024} KB.")
            if rel.endswith(".md"):
                with open(path, encoding="utf-8") as f:
                    text = f.read()
                for target in links(text):
                    to = resolve(target, rel)
                    if to == "..":
                        problems.append(f"{path}: {target} leaves the book.")
                    elif to is not None and to not in have:
                        problems.append(f"{path}: {target} is not in the book.")
            m = re.match(r"^playbooks/([^/]+)\.(md|lock)$", rel)
            if rel.startswith("playbooks/") and not m:
                problems.append(f"{path}: only name.md and name.lock go in playbooks/.")
            if m:
                if not ID.match(m.group(1)):
                    problems.append(f"{path}: playbook names are lower case letters, digits, dots and dashes.")
                if m.group(2) == "lock" and f"playbooks/{m.group(1)}.md" not in have:
                    problems.append(f"{path}: there is no {m.group(1)}.md for this lock.")
                if m.group(2) == "md":
                    with open(path, encoding="utf-8") as f:
                        text = f.read()
                    if f"playbooks/{m.group(1)}.lock" not in have and not re.search(r"^Needs:", text, re.M):
                        problems.append(f"{path}: no {m.group(1)}.lock. Press Prepare in the app and commit the lock too.")
        lessons = [r for r in files if r.startswith("lessons/") and r.endswith(".md")]
        if lessons:
            readme = f"{folder}/README.md"
            if "README.md" not in have:
                problems.append(f"{folder}: a book with lessons needs a README.md outline.")
            else:
                with open(readme, encoding="utf-8") as f:
                    fm = front_matter(f.read())
                if fm is None:
                    problems.append(f"{readme}: start with front matter between --- lines.")
                elif fm.get("id") != book:
                    problems.append(f"{readme}: the folder is named after the pack's id ({fm.get('id') or 'missing'}).")
            for rel in lessons:
                with open(f"{folder}/{rel}", encoding="utf-8") as f:
                    fm = front_matter(f.read())
                if fm is None or not fm.get("path") or not fm.get("unit"):
                    problems.append(f"{folder}/{rel}: front matter needs path: and unit:.")

for p in problems:
    print(p)
print(f"{len(problems)} problem(s)." if problems else "No problems found.")
sys.exit(1 if problems else 0)
