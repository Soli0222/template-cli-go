#!/usr/bin/env python3
"""Initialize a generated repository without executing its application code."""
import argparse
import base64
import json
import os
from pathlib import Path
import re
import subprocess


def initialize(repository, payload_path=None):
    root = Path(__file__).resolve().parents[2]
    metadata = root / ".github/template/metadata.json"
    if not metadata.exists():
        return False
    if repository == json.loads(metadata.read_text())["source"]:
        return False
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+", repository):
        raise ValueError("Expected owner/repository")
    owner, repo = repository.split("/")
    name = re.sub(r"[^a-z0-9-]+", "-", repo.lower()).strip("-")[:63].rstrip("-")
    if not name:
        raise ValueError("Repository name needs at least one letter or digit")
    if (root / "charts/__APP_NAME__").exists() and name != repo.lower():
        raise ValueError("Application repository names must be DNS labels of at most 63 characters")
    replacements = {
        "__REPO_OWNER__": owner,
        "__OCI_OWNER__": owner.lower(),
        "__REPO_NAME__": repo,
        "__APP_NAME__": name,
        "__MODULE_PATH__": f"github.com/{repository}",
        "__IMAGE_NAME__": repository.lower(),
        "__REPOSITORY__": repository,
    }
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
    for relative in filter(None, files):
        if relative.startswith((".github/template/", ".github/workflows/")):
            continue
        path = root / relative
        if not path.is_file() or path.is_symlink():
            continue
        try:
            before = path.read_text()
        except UnicodeDecodeError:
            continue
        after = before
        for placeholder, value in replacements.items():
            after = after.replace(placeholder, value)
        if after != before:
            path.write_text(after)
    chart = root / "charts/__APP_NAME__"
    if chart.exists():
        chart.rename(root / "charts" / name)
    (root / ".github/workflows/init.yaml").unlink(missing_ok=True)
    for path in (root / ".github/template").iterdir():
        if path.is_file():
            path.unlink()
    (root / ".github/template").rmdir()
    if payload_path:
        subprocess.run(["git", "add", "--all"], cwd=root, check=True)
        changes = {"additions": [], "deletions": []}
        for filters, field in (("AM", "additions"), ("D", "deletions")):
            paths = subprocess.check_output([
                "git", "diff", "--cached", "--no-renames", "--name-only",
                f"--diff-filter={filters}", "-z",
            ], cwd=root).decode().split("\0")
            for relative in filter(None, paths):
                item = {"path": relative}
                if field == "additions":
                    item["contents"] = base64.b64encode((root / relative).read_bytes()).decode()
                changes[field].append(item)
        # The API supplies the token's author identity and rejects a raced branch head.
        payload = {
            "query": "mutation($input: CreateCommitOnBranchInput!) { createCommitOnBranch(input: $input) { commit { url } } }",
            "variables": {"input": {
                "branch": {
                    "repositoryNameWithOwner": repository,
                    "branchName": os.environ["DEFAULT_BRANCH"],
                },
                "expectedHeadOid": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
                "message": {
                    "headline": "feat: initialize repository",
                    "body": "Co-authored-by: factory-droid[bot] <138933559+factory-droid[bot]@users.noreply.github.com>",
                },
                "fileChanges": changes,
            }},
        }
        Path(payload_path).write_text(json.dumps(payload))
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", default=os.environ.get("GITHUB_REPOSITORY"), required=False)
    parser.add_argument("--commit-payload")
    args = parser.parse_args()
    initialize(args.repository or "", args.commit_payload)
