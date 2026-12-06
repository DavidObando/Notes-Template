#!/usr/bin/env python3
"""Check knowledge-base metadata, links, structure, and common secret patterns."""

import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


TYPES = frozenset(
    "context investigation project plan decision report meeting reference runbook".split()
)
STATUSES = frozenset("draft active final superseded archived".split())
IGNORED = frozenset({".git", ".venv", "venv", "node_modules", "__pycache__"})
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>]+>|[^)\s]+)")
FIELD = re.compile(r"^(type|status|title):\s*(.*?)\s*$")
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
SECRET_PATTERNS = {
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b"),
    "GitHub fine-grained token": re.compile(r"\bgithub_pat_[A-Za-z0-9_]{40,}\b"),
    "Slack token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b"),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
}


def files_in(root):
    """Yield regular files without following symlinks or dependency trees."""
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if any(part in IGNORED for part in relative.parts):
            continue
        if path.is_symlink() or any(
            parent.is_symlink() for parent in path.parents if root in parent.parents
        ):
            continue
        if path.is_file():
            yield path


def frontmatter_errors(path, text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return []
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return [f"{path}:1: unterminated frontmatter"]
    fields = {}
    errors = []
    for number, line in enumerate(lines[1:end], 2):
        match = FIELD.match(line)
        if not match:
            continue
        name, value = match.groups()
        if name in fields:
            errors.append(f"{path}:{number}: duplicate {name}")
        fields[name] = (value.strip().strip("\"'"), number)
    if "title" in fields:
        for name in ("type", "status"):
            if name not in fields:
                errors.append(f"{path}:1: missing {name} in document frontmatter")
    for name, allowed in (("type", TYPES), ("status", STATUSES)):
        if name in fields and fields[name][0] not in allowed:
            errors.append(f"{path}:{fields[name][1]}: invalid {name}")
    return errors


def markdown_errors(path, text):
    errors = []
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.match(line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence:
            continue
        for match in MARKDOWN_LINK.finditer(line):
            target = match.group(1).strip("<>")
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            if not (path.parent / unquote(url.path)).exists():
                errors.append(f"{path}:{number}: missing local link {target}")
    return errors


def secret_errors(path, text):
    errors = []
    for name, pattern in SECRET_PATTERNS.items():
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            errors.append(f"{path}:{line}: possible {name}; value omitted")
    return errors


def structure_errors(root):
    errors = []

    def require_readme(directory):
        if directory.is_dir() and not (directory / "README.md").is_file():
            errors.append(f"{directory}: missing README.md")

    areas = root / "Areas"
    if areas.is_dir():
        for area in areas.iterdir():
            if not area.is_dir() or area.is_symlink() or area.name.startswith("."):
                continue
            require_readme(area)
            investigations = area / "investigations"
            if investigations.is_dir():
                for year in investigations.iterdir():
                    if not year.is_dir() or year.is_symlink():
                        continue
                    for investigation in year.iterdir():
                        if investigation.is_dir() and not investigation.is_symlink():
                            require_readme(investigation)
    projects = root / "Projects"
    if projects.is_dir():
        for year in projects.iterdir():
            if not year.is_dir() or year.is_symlink():
                continue
            for project in year.iterdir():
                if project.is_dir() and not project.is_symlink():
                    require_readme(project)
    return errors


def check(root):
    errors = structure_errors(root)
    for path in files_in(root):
        try:
            raw = path.read_bytes()
        except OSError as exc:
            errors.append(f"{path}: cannot read: {exc.strerror}")
            continue
        if b"\x00" in raw:
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        errors.extend(secret_errors(path, text))
        if path.suffix.lower() == ".md":
            errors.extend(frontmatter_errors(path, text))
            errors.extend(markdown_errors(path, text))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    root = parser.parse_args().root.resolve()
    if not root.is_dir():
        print(f"Not a directory: {root}", file=sys.stderr)
        return 2
    errors = check(root)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        print(f"{len(errors)} issue(s) found.", file=sys.stderr)
        return 1
    print("Knowledge-base checks passed. Credential pattern scanning is not exhaustive.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
