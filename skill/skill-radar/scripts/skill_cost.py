#!/usr/bin/env python3
"""Estimate what your installed skills cost before you use any of them.

Claude reads the name and description of every installed skill in each session.
This script finds SKILL.md files, estimates that always-on cost, and lists the
heaviest ones. It only reads files. It needs no packages, keys or network.

Usage:
  python skill_cost.py                      # scans ~/.claude
  python skill_cost.py PATH [PATH ...]      # scans the folders you name
  python skill_cost.py --remove a,b,c       # what you would save without a, b, c
  python skill_cost.py --json
"""
import argparse, json, os, re, sys
from pathlib import Path


def frontmatter(text):
    """Return (name, description) from SKILL.md frontmatter, folded text included."""
    m = re.match(r"\ufeff?---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|$)", text, re.S)
    if not m:
        return None, ""
    fields, key = {}, None
    for line in m.group(1).splitlines():
        top = re.match(r"([A-Za-z][\w-]*):\s*(.*)$", line)
        if top:
            key = top.group(1)
            value = top.group(2).strip()
            fields[key] = "" if re.fullmatch(r"[>|][+-]?\d?", value) else value
        elif key and line.strip():
            fields[key] = (fields[key] + " " + line.strip()).strip()
    clean = lambda s: s[1:-1] if len(s) > 1 and s[0] == s[-1] and s[0] in "\"'" else s
    return clean(fields.get("name", "")) or None, clean(fields.get("description", ""))


def tokens(text):
    """Rough estimate: about 4 characters per token in English."""
    return (len(text) + 3) // 4


def scan(paths):
    found, seen = [], set()
    for root in paths:
        for folder, dirs, files in os.walk(root):
            dirs[:] = [d for d in dirs if d not in {"node_modules", ".git"}]
            if "SKILL.md" not in files:
                continue
            f = Path(folder) / "SKILL.md"
            if f.resolve() in seen:
                continue
            seen.add(f.resolve())
            text = f.read_text(encoding="utf-8", errors="replace")
            name, desc = frontmatter(text)
            name = name or f.parent.name
            found.append({"name": name, "always_on": tokens(f"- {name}: {desc}"),
                          "when_used": tokens(text), "path": str(f)})
    return sorted(found, key=lambda s: -s["always_on"])


def main():
    ap = argparse.ArgumentParser(description="Estimate the always-on token cost of installed skills.")
    ap.add_argument("paths", nargs="*", default=[str(Path.home() / ".claude")])
    ap.add_argument("--remove", default="", help="comma-separated skill names you might switch off")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    for p in a.paths:
        if not Path(p).is_dir():
            sys.exit(f"Folder not found: {p}")
    skills = scan(a.paths)
    if not skills:
        sys.exit("No SKILL.md files found in: " + ", ".join(a.paths))
    total = sum(s["always_on"] for s in skills)
    names = {n.strip() for n in a.remove.split(",") if n.strip()}
    saved = sum(s["always_on"] for s in skills if s["name"] in names)
    missing = sorted(names - {s["name"] for s in skills})
    if a.json:
        print(json.dumps({"skills": skills, "total_always_on": total,
                          "saved": saved, "not_found": missing}, indent=2))
        return
    print(f"{len(skills)} skills found. Always-on cost: about {total:,} tokens.\n")
    print(f"{'always on':>9}  {'when used':>9}  skill")
    for s in skills[:a.top]:
        print(f"{s['always_on']:>9,}  {s['when_used']:>9,}  {s['name']}")
    if names:
        print(f"\nWithout {', '.join(sorted(names - set(missing))) or 'none'}: "
              f"about {saved:,} tokens saved ({saved / total:.0%}).")
        if missing:
            print("Not found: " + ", ".join(missing))
    print("\nEstimates use 4 characters per token. Your app may shorten long descriptions,\n"
          "so treat these as a guide for comparing skills.")


if __name__ == "__main__":
    main()
