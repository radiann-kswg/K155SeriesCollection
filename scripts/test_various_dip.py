"""各種 DIP の公開資料と手元の入手履歴の整合を検査する。"""
import json
import unittest

from list_candidates import candidates
from sync_collection import ROOT, formatted, validate


def read_json(path):
    text = path.read_text(encoding="utf-8")
    data = json.loads(text)
    if text != formatted(data):
        raise ValueError("JSON の書式を確認してください")
    return data


class VariousDipTest(unittest.TestCase):
    def setUp(self):
        self.items = read_json(ROOT / "overview/various_dip_series_ic_overview.json")
        self.catalog = {row["PartNumber"]: row for row in self.items}

    def test_catalog_and_sources(self):
        self.assertTrue({"6264", "62256", "NE555"} <= self.catalog.keys())
        validate(self.items, read_json(ROOT / "datasheets/various_dip_sources.json"))

    def test_example(self):
        self.check_history(read_json(ROOT / "getstarting.example/various_dip_series_ic_collection_acquisition_history.example.json"))

    def test_candidates_exclude_received_and_unresolved_parts(self):
        rows = [
            dict(PartNumber="A1", Verified=True, Rarity="Rare"),
            dict(PartNumber="A2", Verified=True, Rarity="Normal"),
            dict(PartNumber="A3", Verified=False, Rarity="Rare"),
            dict(PartNumber="A4", Verified=True, Rarity=""),
            dict(PartNumber="A5", Verified=False, Rarity=None),
        ]
        history = [dict(PartNumber="A1", isConfirmated=None)]
        self.assertEqual(list(candidates(rows, history)), [rows[1]])
        self.assertEqual(list(candidates(rows, [])), rows[:2])

    def test_evidence_counts(self):
        rows = read_json(ROOT / "getstarting.example/various_dip_series_ic_collection_acquisition_history.example.json")
        check = next(iter(rows[0]["GottenItemsCheck"].values()))
        check.update(ItemState="photo", PhotoCount=4, OwnerCount=2)
        self.check_history(rows)
        for invalid in (0, -2, True, "2", None):
            for field in ("PhotoCount", "OwnerCount"):
                original = check[field]
                check[field] = invalid
                with self.assertRaises(AssertionError):
                    self.check_history(rows)
                check[field] = original
        for state in ("owner", "received"):
            check["ItemState"] = state
            with self.assertRaises(AssertionError):
                self.check_history(rows)
        del check["PhotoCount"]
        check["ItemState"] = "owner"
        self.check_history(rows)
        check["ItemState"] = "photo"
        with self.assertRaises(AssertionError):
            self.check_history(rows)

    def test_local_acquisition_dip(self):
        path = ROOT / "getstarting/various_dip_series_ic_collection_acquisition_history.json"
        if not path.exists():
            self.skipTest("手元の台帳なし")
        self.check_history(read_json(path))

    def check_history(self, rows):
        self.assertIsInstance(rows, list)
        parts = [row["PartNumber"] for row in rows]
        self.assertTrue(parts == [pn for pn in self.catalog if pn in parts], "汎用型番の登録・重複・順序を確認")
        seen = set()
        for row in rows:
            self.assertIs(row["isDIP"], self.catalog[row["PartNumber"]]["isDIP"])
            for key in ("GetStartingECS_JP", "Comments", "GottenItemsMN_Other"):
                self.assertTrue(isinstance(row[key], list) and all(isinstance(v, str) and v.strip() for v in row[key]))
            names = row["GottenItemsMN_Other"]
            self.assertTrue(names and len(names) == len(set(names)) and not seen.intersection(names))
            seen.update(names)
            makers = row["GottenItemsMaker"]
            self.assertTrue(isinstance(makers, dict) and set(makers) <= set(names))
            for labels in makers.values():
                self.assertTrue(isinstance(labels, list) and labels and
                                all(isinstance(label, str) and label.strip() for label in labels))
            checks = row["GottenItemsCheck"]
            self.assertTrue(set(checks) == set(names))
            for check in checks.values():
                state, caution = check["ItemState"], check["FakeCaution"]
                self.assertTrue(state in ("photo", "owner", "received"))
                self.assertTrue(caution is None or type(caution) is bool)
                confirmed = True if state in ("photo", "owner") and caution is False else None
                self.assertIs(check["isConfirmated"], confirmed)
                self.assertEqual("PhotoCount" in check, state == "photo")
                if "OwnerCount" in check:
                    self.assertIn(state, ("owner", "photo"))
                for key in ("PhotoCount", "OwnerCount"):
                    if key in check:
                        self.assertTrue(type(check[key]) is int and check[key] > 0)
            flags = [c["FakeCaution"] for c in checks.values()]
            self.assertIs(row["FakeCaution"], True if True in flags else None if None in flags else False)
            complete = all(c["isConfirmated"] is True for c in checks.values())
            self.assertIs(row["isConfirmated"], True if complete else None)
