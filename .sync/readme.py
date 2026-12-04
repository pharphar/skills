"""Regenerate README.md from the SKILL.md frontmatter of every skill folder."""
import pathlib
import re
import sys

repo = pathlib.Path(sys.argv[1])


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        return {}
    fields, key = {}, None
    for line in m.group(1).splitlines():
        top = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if top:
            key, val = top.group(1), top.group(2).strip()
            fields[key] = "" if val in (">", "|", ">-", "|-") else val.strip("\"'")
        elif key and line.startswith((" ", "\t")):
            fields[key] = (fields[key] + " " + line.strip()).strip()
    return fields


def short(desc, limit=140):
    desc = desc.replace("|", "\\|")
    first = re.split(r"(?<=[.!?])\s", desc, maxsplit=1)[0]
    return first if len(first) <= limit else first[: limit - 1].rstrip() + "…"


rows = []
for skill in sorted(repo.glob("*/SKILL.md")):
    fm = frontmatter(skill.read_text(encoding="utf-8"))
    name = skill.parent.name
    rows.append(f"| [{name}]({name}) | {short(fm.get('description', ''))} | {fm.get('license', '—') or '—'} |")

readme = "\n".join([
    "# skills",
    "",
    "Where skills comes to lie..",
    "",
    "| Skill | Description | License |",
    "|---|---|---|",
    *rows,
    "",
    "Each folder contains a `SKILL.md`. Copy a folder into `~/.claude/skills/` to use it.",
    "",
    "This list is generated automatically by `.sync/sync.sh`.",
    "",
])
(repo / "README.md").write_text(readme, encoding="utf-8")
