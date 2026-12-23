"""Check which GitHub Actions badges cover the current main commit."""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen

PROFILE = Path(__file__).resolve().parents[1] / "README.md"
BADGE = re.compile(
    r"\[!\[[^\]]+\]\((https://github\.com/([\w.-]+/[\w.-]+)/actions/workflows/"
    r"([\w.-]+\.ya?ml))/badge\.svg\?branch=main&event=push\)\]\(\1\)"
)


def workflows(markdown):
    """Use the linked badges as the manifest. Each link must open its own workflow."""
    projects = {}
    for line in markdown.splitlines():
        if "/badge.svg" not in line:
            continue
        match = BADGE.search(line)
        if not match or line.count("/badge.svg") != 1:
            raise ValueError(f"Invalid workflow badge: {line}")
        _, repo, filename = match.groups()
        files = projects.setdefault(repo, [])
        if filename in files:
            raise ValueError(f"Duplicate workflow: {repo}/{filename}")
        files.append(filename)
    if not projects:
        raise ValueError("No workflow badges found")
    return projects


def assess(workflow, sha, runs):
    """Return the status, current run ID and any relevant earlier pass."""
    candidates = sorted(
        (r for r in runs if r["event"] == "push" and r["head_branch"] == "main"
         and r["path"] == f".github/workflows/{workflow}"),
        key=lambda r: r["run_number"], reverse=True,
    )
    current = next((r for r in candidates if r["head_sha"] == sha), None)
    status = "unverified"
    if current and current["status"] == "completed":
        if current["conclusion"] == "success":
            return "verified", current["id"], None
        status = current["conclusion"] or "unverified"

    previous = next((r["id"] for r in candidates
                     if r["head_sha"] != sha and r["status"] == "completed"
                     and r["conclusion"] == "success"
                     and (not current or r["run_number"] < current["run_number"])), None)
    return status, current["id"] if current else None, previous


def github(path):
    request = Request(f"https://api.github.com/{path}", headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-badge-checker",
    })
    with urlopen(request, timeout=12) as response:
        return json.load(response)


def check(projects, fetch=github):
    passed = True
    for repo, files in projects.items():
        try:
            sha = fetch(f"repos/{repo}/branches/main")["commit"]["sha"]
            runs = fetch(f"repos/{repo}/actions/runs?branch=main&event=push&per_page=30")
            base = f"https://github.com/{repo}/actions/runs"
            for filename in files:
                state, current, previous = assess(filename, sha, runs["workflow_runs"])
                print(f"{state:12} {repo}@{sha[:8]}  {filename}")
                if current:
                    print(f"  current run    {base}/{current}")
                if previous:
                    print(f"  previous pass  {base}/{previous}")
                if state != "verified":
                    passed = False
        except (OSError, KeyError, TypeError, ValueError) as error:
            print(f"{repo}: unavailable ({error})", file=sys.stderr)
            passed = False
    return passed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    projects = workflows(PROFILE.read_text(encoding="utf-8"))
    parser.add_argument("repository", nargs="?", choices=projects, help="check only this owner/repo")
    repo = parser.parse_args().repository
    return 0 if check({repo: projects[repo]} if repo else projects) else 1


if __name__ == "__main__":
    sys.exit(main())
