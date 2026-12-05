#!/usr/bin/env python3
"""Check that every skills/<name>/SKILL.md is well formed."""
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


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
                    fields[key.strip()] = value.strip().strip("\"'")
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
    name, desc = fields.get("name", ""), fields.get("description", "")
    errors = []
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


def main():
    folders = sorted(p for p in Path("skills").glob("*") if p.is_dir())
    errors = [e for f in folders for e in check(f)]
    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: {len(folders)} skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
