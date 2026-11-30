"""Verify the public inventory and the separately mounted mail receipt."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from skills import __main__ as catalog


class PublishedSkills(unittest.TestCase):
    def test_snapshot_covers_each_published_leaf_once(self):
        snapshot = json.loads(catalog.SNAPSHOT.read_bytes())
        indexed = {}
        for family, (prefix, _) in catalog.COLLECTIONS.items():
            if family == "boolean":
                continue
            for number in range(1, 13):
                rows = catalog.lookup(family, f"{prefix}{number:02}")["leaves"]
                self.assertEqual(len(rows), 20)
                for row in rows:
                    key = row["path"].split("/prepared/groups/")[1]
                    self.assertNotIn(key, indexed)
                    indexed[key] = row["sha256"]
        self.assertEqual(indexed, snapshot)

    def test_mail_paths_and_receipt_are_independent_of_local_availability(self):
        with TemporaryDirectory() as tmp, patch.object(catalog, "ROOT", Path(tmp)):
            base = Path(tmp)
            training = Path("storage/balanced_mail_order_en_v1/mail/instances/MX01/training20/trajectories.jsonl")
            (base / training).parent.mkdir(parents=True)
            (base / training).write_text("".join(json.dumps({"id": f"H{i:02}"}) + "\n" for i in range(1, 21)))
            result = catalog.lookup("boolean", "MX01")
            leaf = base / result["leaves"][0]["path"]
            self.assertFalse(result["receipt_available"])
            self.assertIsNone(result["leaves"][0]["sha256"])
            self.assertEqual(result["leaves"][0]["status"], "missing")
            leaf.parent.mkdir(parents=True)
            leaf.write_bytes(b"published")
            self.assertEqual(catalog.lookup("boolean", "MX01")["leaves"][0]["status"], "present_without_receipt")
            receipt = base / result["receipt"]
            digest = hashlib.sha256(b"published").hexdigest()
            hashes = {(base / row["path"]).relative_to(receipt.parent).as_posix(): digest for row in result["leaves"]}
            receipt.write_text(json.dumps({"prepared_hashes": hashes}))
            self.assertEqual(catalog.lookup("boolean", "MX01")["leaves"][0]["status"], "verified")
            leaf.write_bytes(b"changed")
            self.assertEqual(catalog.lookup("boolean", "MX01")["leaves"][0]["status"], "hash_mismatch")
