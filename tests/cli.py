"""Exercise the public command mapping with a local fake transport."""

import runpy
from pathlib import Path
from types import SimpleNamespace
import unittest

module = runpy.run_path(str(Path(__file__).resolve().parents[1] / "cli/oc"))


class Local:
    def __init__(self):
        self.sent = []

    def call(self, name, args):
        self.sent.append((name, args))
        return dict(state="completed", task_id="ct_example", result={"saved": True})


class Commands(unittest.TestCase):
    def setUp(self):
        self.client = Local()
        self.opts = SimpleNamespace(
            repository="repository_one",
            lesson=None,
            draft=None,
            operation="same-id",
            batch=None,
            all_pages=False,
            timeout=0,
        )

    def run_one(self, cmd, data):
        return list(module["execute"](self.client, cmd, data, self.opts))

    def test_preview_only_revert(self):
        self.run_one("revert", {"edits": [{"path": [2], "before": "old", "after": "new"}]})
        name, parameters = self.client.sent[0]
        self.assertEqual(name, "preview_correction")
        self.assertEqual(parameters["edits"], [dict(path=[2], before="new", after="old")])

    def test_batch(self):
        self.opts.batch = "example"
        steps = [
            dict(tool="compare_pr", arguments={"repository_id": "repository_" + k}, operation_id="id-" + k)
            for k in ["a", "b"]
        ]
        self.assertEqual(len(self.run_one("push", steps)), 2)
        self.assertTrue(all(args["batch_id"] == "example" for _, args in self.client.sent))
        steps[1]["tool"] = "merge_pr"
        with self.assertRaises(ValueError):
            self.run_one("push", steps)
        self.assertEqual(len(self.client.sent), 2)

    def test_required_identity(self):
        self.opts.operation = None
        with self.assertRaises(ValueError):
            self.run_one("commit", {})
        self.assertFalse(self.client.sent)

    def test_polling_budget_does_not_mutate(self):
        task = {"task_id": "ct_example", "state": "running", "poll_after_ms": 100}
        self.assertEqual(module["wait_for"](self.client, task, 0), task)
        self.assertFalse(self.client.sent)


if __name__ == "__main__":
    unittest.main()
