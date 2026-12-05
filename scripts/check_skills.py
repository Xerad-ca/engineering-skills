#!/usr/bin/env python3
"""Check that every skills/<name>/SKILL.md is well formed."""
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
README_ROW_RE = re.compile(r"^\|\s*\[[^\]]*\]\(skills/([^/)]+)/SKILL\.md\)")
README = Path("README.md")
DROPDOWN = Path(".github/ISSUE_TEMPLATE/skill-problem.yml")


def parse(text):
    """Return (frontmatter dict, body), or None if there is no closed block."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            fields = {}
            for raw in lines[1:i]:
                key, sep, value = raw.partition(":")
                if sep and not raw.startswith((" ", "\t")):
                    fields[key.strip()] = value.strip()
            return fields, "\n".join(lines[i + 1:])
    return None


def check(folder):
    path = folder / "SKILL.md"
    if not path.is_file():
        return [f"{path}: missing"]
    parsed = parse(path.read_text(encoding="utf-8"))
    if parsed is None:
        return [f"{path}: no frontmatter block closed by ---"]
    fields, body = parsed
    errors = []
    for key in ("name", "description"):
        if fields.get(key, "").startswith((">", "|")):
            errors.append(f"{path}: {key} must be on one line")
    name = fields.get("name", "").strip("\"'")
    desc = fields.get("description", "").strip("\"'")
    if name != folder.name:
        errors.append(f"{path}: name '{name}' does not match folder '{folder.name}'")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{path}: name must be lowercase-hyphen and at most 64 chars")
    if not desc or len(desc) > 1024:
        errors.append(f"{path}: description must be 1-1024 chars")
    if not body.strip():
        errors.append(f"{path}: body is empty")
    errors += [f"{p}: unexpected file" for p in sorted(folder.iterdir()) if p.name != "SKILL.md"]
    return errors


def readme_names():
    """Skill names that have a row in the README table."""
    lines = README.read_text(encoding="utf-8").splitlines()
    return [m.group(1) for m in map(README_ROW_RE.match, lines) if m]


def dropdown_names():
    """Skill names in the issue form dropdown, without 'other'."""
    names, in_skill, in_options = [], False, False
    for raw in DROPDOWN.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("- type:"):
            in_skill = in_options = False
        elif line == "id: skill":
            in_skill = True
        elif in_skill and line == "options:":
            in_options = True
        elif in_options and line.startswith("- "):
            names.append(line[2:].strip().strip("\"'"))
        elif in_options and line:
            in_options = False
    return [n for n in names if n != "other"]


def drift(folders):
    """Compare skill folders with the README table and the dropdown."""
    have = {f.name for f in folders}
    errors = []
    for path, listed, where in ((README, readme_names, "the table"), (DROPDOWN, dropdown_names, "the dropdown")):
        if not path.is_file():
            errors.append(f"{path}: missing")
            continue
        names = set(listed())
        errors += [f"{path}: skill '{n}' is missing from {where}" for n in sorted(have - names)]
        errors += [f"{path}: '{n}' in {where} has no folder in skills/" for n in sorted(names - have)]
    return errors


def main():
    folders = sorted(p for p in Path("skills").glob("*") if p.is_dir())
    errors = [e for f in folders for e in check(f)] + drift(folders)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: {len(folders)} skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
