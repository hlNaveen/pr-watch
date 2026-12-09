"""Report the state of public GitHub pull requests, without credentials."""
import argparse
import json
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

PATTERN = re.compile(r"(?:https://github\.com/)?([A-Za-z0-9][A-Za-z0-9-]*)/([A-Za-z0-9_.-]+)(?:/pull/|#)([1-9][0-9]{0,9})/?")

def parse_ref(value):
    match = PATTERN.fullmatch(value)
    if not match or match[2] in {".", ".."}:
        raise argparse.ArgumentTypeError("use OWNER/REPO#NUMBER or a GitHub pull request URL")
    return match.groups()

def get_state(data):
    if data.get("merged") or data.get("merged_at"):
        return "merged"
    if data.get("state") == "closed":
        return "closed without merge"
    if data.get("state") == "open":
        return "open (draft)" if data.get("draft") else "open"
    return "unknown"

def fetch(ref):
    owner, repo, number = ref
    request = Request(
        f"https://api.github.com/repos/{owner}/{repo}/pulls/{number}",
        headers={"User-Agent":"PR-Watch-CLI", "Accept":"application/vnd.github+json"},
    )
    with urlopen(request, timeout=10) as response:
        return json.load(response)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pull_requests", nargs="+", type=parse_ref)
    args = parser.parse_args()
    status = 0
    for ref in dict.fromkeys(args.pull_requests):
        owner, repo, number = ref
        name = f"{owner}/{repo}#{number}"
        try:
            state = get_state(fetch(ref))
        except HTTPError as exc:
            print(f"{name}: GitHub HTTP {exc.code}", file=sys.stderr)
            status = 1
            continue
        except (URLError, OSError, ValueError) as exc:
            print(f"{name}: could not read the GitHub response: {exc}", file=sys.stderr)
            status = 1
            continue
        print(f"{name}: {state}  https://github.com/{owner}/{repo}/pull/{number}")
        if state == "unknown":
            status = 1
    return status

if __name__ == "__main__":
    raise SystemExit(main())
