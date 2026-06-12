import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import profile_stats as ps


PROFILE = {"login": "ShonjoyAZ", "public_repos": 12, "followers": 7, "following": 3}
REPOS = [
    {"name": "taskapi", "stargazers_count": 5, "language": "JavaScript", "fork": False},
    {"name": "csv-insight", "stargazers_count": 3, "language": "Python", "fork": False},
    {"name": "dsa-journal", "stargazers_count": 1, "language": "Python", "fork": False},
    {"name": "some-fork", "stargazers_count": 99, "language": "Go", "fork": True},
    {"name": "empty", "stargazers_count": 0, "language": None, "fork": False},
]


def fake_fetch(payloads):
    def _fetch(url):
        return payloads["repos"] if url.endswith("/repos?per_page=100&sort=updated") else payloads["profile"]
    return _fetch


