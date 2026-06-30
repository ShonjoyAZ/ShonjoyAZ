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


class CollectTests(unittest.TestCase):
    def test_counts_stars_and_skips_forks(self):
        snapshot = ps.collect("ShonjoyAZ", fake_fetch({"profile": PROFILE, "repos": REPOS}))
        self.assertEqual(snapshot.public_repos, 12)
        self.assertEqual(snapshot.followers, 7)
        self.assertEqual(snapshot.stars, 9)  # 5 + 3 + 1, the forked repo's 99 are excluded

    def test_languages_sorted_by_frequency(self):
        snapshot = ps.collect("ShonjoyAZ", fake_fetch({"profile": PROFILE, "repos": REPOS}))
        self.assertEqual(snapshot.languages[0], ("Python", 2))
        self.assertIn(("JavaScript", 1), snapshot.languages)
        self.assertNotIn("Go", [name for name, _ in snapshot.languages])

    def test_empty_repo_list_is_safe(self):
        snapshot = ps.collect("ShonjoyAZ", fake_fetch({"profile": PROFILE, "repos": []}))
        self.assertEqual(snapshot.stars, 0)
        self.assertEqual(snapshot.languages, ())

    def test_bad_payload_raises(self):
        with self.assertRaises(ps.ApiError):
            ps.collect("ShonjoyAZ", lambda url: ["not", "a", "dict"])


class RenderTests(unittest.TestCase):
    def setUp(self):
        self.snapshot = ps.collect("ShonjoyAZ", fake_fetch({"profile": PROFILE, "repos": REPOS}))

    def test_block_is_marked(self):
        block = ps.render(self.snapshot)
        self.assertTrue(block.startswith(ps.START))
        self.assertTrue(block.endswith(ps.END))

    def test_block_contains_real_numbers(self):
        block = ps.render(self.snapshot)
        self.assertIn("**12**", block)
        self.assertIn("**7**", block)
        self.assertIn("`Python`", block)


