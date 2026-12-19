"""Quick checks a pull request can run without the app's own checker.

Prints each problem as `path: message` and exits 1 if there are any.
"""
import os
import re
import sys

MAX_BYTES = 256 * 1024
PLAYBOOK_NAME = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
PACK_FILE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*(/[A-Za-z0-9][A-Za-z0-9._-]*)*$")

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


# Playbooks: playbooks/<name>.md, and its <name>.lock.
if os.path.isdir("playbooks"):
    for name in sorted(os.listdir("playbooks")):
        path = f"playbooks/{name}"
        if name.startswith("."):
            continue
        stem, ext = os.path.splitext(name)
        if ext not in (".md", ".lock"):
            problems.append(f"{path}: only .md and .lock files go here.")
            continue
        if not PLAYBOOK_NAME.match(stem):
            problems.append(f"{path}: file names are lower case letters, digits, dots and dashes.")
        if os.path.getsize(path) > MAX_BYTES:
            problems.append(f"{path}: over 256 KB.")
        if ext == ".lock" and not os.path.exists(f"playbooks/{stem}.md"):
            problems.append(f"{path}: there is no {stem}.md for this lock.")
        if ext == ".md":
            with open(path, encoding="utf-8") as f:
                text = f.read()
            if not text.lstrip().startswith("# ") and not text.startswith("---"):
                problems.append(f"{path}: start with the playbook's title, as `# Title`.")
            if not os.path.exists(f"playbooks/{stem}.lock") and not re.search(r"^Needs:", text, re.M):
                problems.append(f"{path}: no {stem}.lock. Press Prepare in the app and commit the lock too.")

# Lesson packs: lessons/<pack-id>/ with a README.md whose id is the folder's name.
if os.path.isdir("lessons"):
    for pack in sorted(os.listdir("lessons")):
        folder = f"lessons/{pack}"
        if pack.startswith(".") or not os.path.isdir(folder):
            continue
        readme = f"{folder}/README.md"
        if not os.path.exists(readme):
            problems.append(f"{folder}: a pack needs a README.md.")
        else:
            with open(readme, encoding="utf-8") as f:
                fm = front_matter(f.read())
            if fm is None:
                problems.append(f"{readme}: start with front matter between --- lines.")
            elif fm.get("id") != pack:
                problems.append(f"{readme}: the folder is named after the pack's id ({fm.get('id') or 'missing'}).")
            elif not fm.get("author"):
                problems.append(f"{readme}: put your name in author:.")
        for root, dirs, files in os.walk(folder):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            for name in files:
                path = os.path.join(root, name)
                rel = os.path.relpath(path, folder).replace(os.sep, "/")
                if name.startswith(".") or rel.startswith("eval/"):
                    continue
                if not PACK_FILE.match(rel) or "~" in rel:
                    problems.append(f"{path}: file names are letters, digits, dots and dashes.")
                if os.path.getsize(path) > MAX_BYTES:
                    problems.append(f"{path}: over 256 KB.")
                if rel.startswith("lessons/") and rel.endswith(".md"):
                    with open(path, encoding="utf-8") as f:
                        fm = front_matter(f.read())
                    if fm is None or not fm.get("path") or not fm.get("unit"):
                        problems.append(f"{path}: front matter needs path: and unit:.")

for p in problems:
    print(p)
print(f"{len(problems)} problem(s)." if problems else "No problems found.")
sys.exit(1 if problems else 0)
