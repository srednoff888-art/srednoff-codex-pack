import unittest

import check_principal_pair as pair


class PairTest(unittest.TestCase):
    def test_requires_equivalent_environment_and_independent_sessions(self):
        digest = "a" * 64
        base = {
            "base_revision": "pinned",
            "model": "demo",
            "runtime": "demo",
            "reasoning": "explicit",
            **{f"{field}_sha256": digest for field in
               ("environment", "tools", "prompt", "oracle", "isolation_profile", "patch")},
        }
        pin = {"revision": "pinned"}
        control = dict(base, arm="control", session="one")
        enhanced = dict(base, arm="enhanced", session="two")
        pair.validate_pair(pin, control, enhanced)
        for change in ({"session": "one"}, {"model": "other"}, {"oracle_sha256": "z" * 64},
                       {"tools_sha256": "b" * 64}, {"base_revision": "moving"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                pair.validate_pair(pin, control, {**enhanced, **change})
