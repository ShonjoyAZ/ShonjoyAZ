#!/usr/bin/env python3
"""Refresh the statistics block in the profile README.

Fetches public data from the GitHub REST API with nothing but the standard
library, then rewrites the region between the STATS markers in README.md.

    python3 scripts/profile_stats.py --dry-run
    python3 scripts/profile_stats.py

Exit codes:
    0  README is up to date (or was updated)
    1  the API request failed
    2  the markers are missing from README.md
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

API = "https://api.github.com"
USER = "ShonjoyAZ"
START = "<!-- STATS:START -->"
END = "<!-- STATS:END -->"
TIMEOUT = 10


class ApiError(RuntimeError):
    """Raised when the GitHub API cannot be queried."""


@dataclass(frozen=True)
class Snapshot:
    login: str
    public_repos: int
    followers: int
    following: int
    stars: int
    languages: tuple[tuple[str, int], ...]

    def as_row(self) -> str:
        return (
            f"| Repositories | Followers | Stars earned | Languages used |\n"
            f"| :---: | :---: | :---: | :---: |\n"
            f"| **{self.public_repos}** | **{self.followers}** | **{self.stars}** | "
            f"**{len(self.languages)}** |\n"
        )


def fetch(url: str) -> object:
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": f"{USER}-profile-readme",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            return json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        raise ApiError(f"cannot read {url}: {exc}") from exc


def collect(user: str = USER, fetch=fetch) -> Snapshot:
    """Build a snapshot from the API. ``fetch`` is injectable for tests."""
    profile = fetch(f"{API}/users/{user}")
    if not isinstance(profile, dict):
        raise ApiError("unexpected profile payload")
    repos = fetch(f"{API}/users/{user}/repos?per_page=100&sort=updated")
    if not isinstance(repos, list):
        repos = []
    counts: dict[str, int] = {}
    stars = 0
    for repo in repos:
        if not isinstance(repo, dict) or repo.get("fork"):
            continue
        stars += int(repo.get("stargazers_count", 0) or 0)
        language = repo.get("language")
        if language:
            counts[language] = counts.get(language, 0) + 1
    languages = tuple(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))
    return Snapshot(
        login=str(profile.get("login", user)),
        public_repos=int(profile.get("public_repos", 0)),
        followers=int(profile.get("followers", 0)),
        following=int(profile.get("following", 0)),
        stars=stars,
        languages=languages,
    )


def render(snapshot: Snapshot) -> str:
    top = " · ".join(f"`{name}`" for name, _ in snapshot.languages[:6]) or "_collecting data_"
    return (
        f"{START}\n"
        f"{snapshot.as_row()}\n"
        f"<sub>Most used: {top} — updated automatically by "
        f"[`scripts/profile_stats.py`](scripts/profile_stats.py)</sub>\n"
        f"{END}"
    )


def update(readme: Path, block: str) -> bool:
    """Replace the marked region. Returns True when the file changed."""
    text = readme.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise LookupError("stats markers not found in README.md")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    updated = pattern.sub(lambda _: block, text)
    if updated == text:
        return False
    readme.write_text(updated, encoding="utf-8")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--readme", type=Path, default=Path("README.md"))
    parser.add_argument("--dry-run", action="store_true", help="print the block, write nothing")
    args = parser.parse_args(argv)

    try:
        snapshot = collect()
    except ApiError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    block = render(snapshot)
    if args.dry_run:
        print(block)
        return 0

    try:
        changed = update(args.readme, block)
    except (LookupError, FileNotFoundError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print("README updated" if changed else "README already current")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
