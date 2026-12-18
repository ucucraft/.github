#!/usr/bin/env python3
"""Open GitHub issues for the entries of a repo's TESTING.md.

Each `### title` under `## Known bugs` becomes a Bug issue, and each one under
`## To test` a Testing issue, with the matching label and issue type. The text
below the heading is the issue body. Once the issue exists, its number is
written after the heading (`### Title · #12`), so running again opens nothing
twice. An issue with the same title that already exists is linked, not copied.

    python3 scripts/sync_issues.py ../ucucraft-auth [--dry-run]

Needs the gh CLI, logged in with the repo scope.
"""
import json, re, subprocess, sys
from pathlib import Path

KINDS = {"known bugs": ("Bug", "bug", "[Bug] "), "to test": ("Testing", "testing", "[Testing] ")}
HEADING = re.compile(r"^### (.+?)(?: · #(\d+))?\s*$")


def gh(*args, payload=None):
    out = subprocess.run(["gh", *args], input=json.dumps(payload) if payload else None,
                         capture_output=True, text=True)
    if out.returncode:
        sys.exit(f"gh {' '.join(args[:3])} failed: {out.stderr.strip()}")
    return json.loads(out.stdout) if out.stdout.strip() else None


def repo_of(checkout):
    url = subprocess.run(["git", "-C", str(checkout), "remote", "get-url", "origin"],
                         capture_output=True, text=True, check=True).stdout.strip()
    return re.search(r"github\.com[:/](.+?)(?:\.git)?$", url).group(1)


def entries(lines):
    kind, current = None, None
    for i, line in enumerate(lines):
        if line.startswith("## "):
            kind = KINDS.get(line[3:].strip().lower())
            current = None
            continue
        m = HEADING.match(line)
        if m and kind:
            current = {"line": i, "title": m.group(1), "number": m.group(2), "kind": kind, "body": []}
            yield current
        elif current is not None:
            current["body"].append(line)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    checkout = Path(args[0] if args else ".").resolve()
    path = checkout / "TESTING.md"
    repo = repo_of(checkout)
    lines = path.read_text().split("\n")
    found = list(entries(lines))
    existing = {}
    for page in gh("api", "--paginate", "--slurp", f"repos/{repo}/issues?state=all&per_page=100"):
        for issue in page:
            if "pull_request" not in issue:
                existing[issue["title"]] = issue["number"]
    opened = linked = 0
    for e in found:
        if e["number"]:
            continue
        issue_type, label, prefix = e["kind"]
        title = prefix + e["title"]
        number = existing.get(title)
        if number:
            linked += 1
        elif dry:
            print(f"would open  {issue_type:8} {title}")
            continue
        else:
            body = "\n".join(e["body"]).strip() + (
                f"\n\n---\nFrom [TESTING.md](https://github.com/{repo}/blob/main/TESTING.md)."
                " When this is done, close the issue and remove the entry there.")
            number = gh("api", f"repos/{repo}/issues", "--method", "POST", "--input", "-",
                        payload={"title": title, "body": body, "labels": [label], "type": issue_type})["number"]
            opened += 1
            print(f"opened #{number:<4} {issue_type:8} {title}")
        lines[e["line"]] = f"### {e['title']} · #{number}"
    if not dry:
        path.write_text("\n".join(lines))
    print(f"{repo}: {opened} opened, {linked} linked to existing issues, "
          f"{sum(1 for e in found if e['number'])} already numbered")


if __name__ == "__main__":
    main()
