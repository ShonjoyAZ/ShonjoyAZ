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


