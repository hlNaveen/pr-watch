import argparse
import unittest
from pr_watch import get_state, parse_ref

class PRWatchTests(unittest.TestCase):
    def test_short_ref(self):
        self.assertEqual(parse_ref("docker/docs#26930"), ("docker", "docs", "26930"))

    def test_github_url(self):
        self.assertEqual(parse_ref("https://github.com/docker/docs/pull/26931"), ("docker", "docs", "26931"))

    def test_invalid_refs(self):
        for value in ("https://example.com/docker/docs/pull/1", "docker/../pull/1", "docker/docs#0"):
            with self.subTest(value=value), self.assertRaises(argparse.ArgumentTypeError):
                parse_ref(value)

    def test_states(self):
        for data, expected in [
            ({"state":"open"}, "open"),
            ({"state":"open","draft":True}, "open (draft)"),
            ({"state":"closed"}, "closed without merge"),
            ({"state":"closed","merged":True}, "merged"),
            ({}, "unknown"),
        ]:
            with self.subTest(data=data):
                self.assertEqual(get_state(data),expected)
