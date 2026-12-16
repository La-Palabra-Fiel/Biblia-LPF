"""Structural-only pilot regression tests; no Scripture edits or network calls."""
import copy
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from macula_advisory_export import (
    checked_tree, clause_hints, finite, require_committed, scope_tuple, select_sentences,
)


def word(n):
    return {"kind": "word", "status": "mapped-anchor", "trTokenId": f"1JN.2.1.w{n:03}",
            "maculaTerminalId": f"n62002001{n:03}"}


def group(n, children, **attrs):
    return {"kind": "group", "status": "exact-candidate", "candidateNodeId": f"test-{n}",
            "category": "cl", "children": children, **attrs}


class StructuralTests(unittest.TestCase):
    def test_authorized_scope_only(self):
        self.assertEqual(scope_tuple("1juan", "2:1-2"), ("1juan", 2, 1, 2))
        for book, scope in [("romanos", "2:1-2"), ("1juan", "2:1-3"), ("1juan", "all")]:
            with self.assertRaises(ValueError):
                scope_tuple(book, scope)

    def test_rejects_unresolved_and_semantic_fields(self):
        for change in [{"status": "hold-token-disagreement"}, {"gloss": "not structural"}, {"referent": "not structural"}]:
            node = {**word(1), **change}
            with self.assertRaises(ValueError):
                checked_tree(node)

    def test_does_not_invent_finite_for_correlative_phrase(self):
        for tag in ["V-PAI-1S", "V-2AAS-2P", "V-2AAS-3S", "V-PAI-1P", "V-PAI-3S"]:
            self.assertTrue(finite(tag), tag)
        for tag in ["N-NSM", "ADV", "CONJ", "V-AAN", "V-PAP-NSM"]:
            self.assertFalse(finite(tag), tag)

    def test_parent_and_contiguous_exercise_preserve_full_constituent(self):
        # A main verb surrounds an embedded finite. Its exercise span must not
        # falsely swallow that embedded clause, while the constituent includes it.
        root = group(1, [word(1), group(2, [word(2), word(3)], function="adv", rule="sub-CL"), word(4), word(5)])
        tokens = [{"tokenId": f"1JN.2.1.w{n:03}", "sequence": n-1, "readerTokenId": f"2:1:{n}",
                   "morphology": "V-PAI-1S" if n == 4 else "V-2AAS-3S" if n == 3 else "CONJ"}
                  for n in range(1, 6)]
        hints = clause_hints([{"roots": [root]}], tokens)
        self.assertEqual(hints["2:1:3"]["parentFiniteVerbId"], "2:1:4")
        self.assertEqual(hints["2:1:4"]["exerciseSpan"], {"startTokenId": "2:1:4", "endTokenId": "2:1:5"})
        self.assertEqual(hints["2:1:4"]["constituentSpan"], {"startTokenId": "2:1:1", "endTokenId": "2:1:5"})

    def test_scope_cannot_cut_a_sentence(self):
        outside = {**word(2), "trTokenId": "1JN.2.3.w001"}
        candidate = {"sentences": [{"candidateSentenceId": "test", "roots": [group(1, [word(1), outside])]}]}
        with self.assertRaisesRegex(ValueError, "cuts a structural sentence"):
            select_sentences(candidate, 2, 1, 2)

    def test_uncommitted_bound_input_is_refused(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            subprocess.run(["git", "init", "--quiet", str(root)], check=True)
            (root / "input").write_text("committed")
            subprocess.run(["git", "-C", str(root), "add", "input"], check=True)
            subprocess.run(["git", "-C", str(root), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                            "commit", "--quiet", "-m", "Fixture"], check=True)
            require_committed(root, ["input"])
            (root / "input").write_text("changed")
            with self.assertRaisesRegex(ValueError, "not committed"):
                require_committed(root, ["input"])


if __name__ == "__main__":
    unittest.main()
