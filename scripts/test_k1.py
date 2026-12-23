"""K1 系の公開資料と手元の入手履歴の整合を検査する。"""
import json
import unittest

from check_overview import RARITIES
from list_candidates import candidates
from sync_collection import ROOT, formatted, validate


def read_json(path):
    text = path.read_text(encoding="utf-8")
    data = json.loads(text)
    if text != formatted(data):
        raise ValueError("JSON の書式を確認してください")
    return data


class K1Test(unittest.TestCase):
    def setUp(self):
        self.items = read_json(ROOT / "overview/K1_series_ic_overview.json")
        self.catalog = {row["PartNumber"]: row for row in self.items}

    def test_catalog_and_sources(self):
        self.assertTrue({"К1ЛР551", "К131ЛР3", "К155ИД1"} <= self.catalog.keys())
        validate(self.items, read_json(ROOT / "datasheets/K1_sources.json"))

    def test_example(self):
        self.catalog = {"К199ЛА9": {"Rarity": ""}}
        self.check_history(read_json(ROOT / "getstarting.example/K1_series_ic_collection_acquisition_history.example.json"))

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
        rows = read_json(ROOT / "getstarting.example/K1_series_ic_collection_acquisition_history.example.json")
        self.catalog = {"К199ЛА9": {"Rarity": ""}}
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
        self.check_history(rows)

    def test_local_acquisition(self):
        path = ROOT / "getstarting/K1_series_ic_collection_acquisition_history.json"
        if not path.exists():
            self.skipTest("手元の台帳なし")
        self.check_history(read_json(path))

    def test_separate_series_and_links(self):
        seven = ROOT.parent if ROOT.name == "seriesK1" else ROOT.parent / "7400SeriesCollection"
        master = seven / "overview/7400_series_ic_overview.json"
        guide = (ROOT / "usage/checklist.md").read_text(encoding="utf-8")
        for item in self.items:
            for num in item.get("CompatiblePartNumbers", []):
                self.assertIn(f"### {num}\n", guide)
        if not master.exists():
            self.skipTest("隣の 7400SeriesCollection なし")
        from check_overview import crossref
        rows = json.loads(master.read_bytes())
        self.assertEqual(crossref(self.items, rows), [])
        for row in rows:
            for other in row.get("CompatiblePartNumbers", []):
                if other not in self.catalog:
                    continue
                num = row["PartNumber"]
                rel = f"usage/{row['Category']}/{num}/{num}.md"
                page = (seven / rel).read_text(encoding="utf-8")
                section = guide.split(f"### {num}\n", 1)[1].split("\n##", 1)[0]
                self.assertIn(f"(https://github.com/radiann-kswg/7400SeriesCollection/blob/main/{rel})", section)
                self.assertIn(f"(parts/{other}/{other}.md)", section)
                self.assertIn(f"(../../../seriesK1/usage/parts/{other}/{other}.md)", page)
        history = seven / "getstarting/7400_series_ic_collection_acquisition_history.json"
        if history.exists():
            registered = {name for item in self.items for name in
                          [item["PartNumber"], item["LatinPartNumber"], *item.get("Aliases", [])]}
            for row in json.loads(history.read_bytes()):
                for mpn in row["GottenItemsCheck"]:
                    self.assertTrue(registered.isdisjoint(mpn.split("/")), "74 系側に K1 系の実型番あり")

    def check_history(self, rows):
        self.assertIsInstance(rows, list)
        parts = [row["PartNumber"] for row in rows]
        self.assertTrue(parts == [pn for pn in self.catalog if pn in parts], "汎用型番の登録・重複・順序を確認")
        seen = set()
        for row in rows:
            item = self.catalog[row["PartNumber"]]
            self.assertEqual(row["LedgerVersion"], 2)
            self.assertEqual(row["Rarity"], item["Rarity"])
            self.assertEqual("isDIP" in row, "isDIP" in item)
            self.assertIs(row.get("isDIP"), item.get("isDIP"))
            for key in ("GetStartingECS_JP", "Comments", "GottenItemsMN_Other", "GottenItemsMN_CMOS", "GottenItemsMN_TTL"):
                self.assertTrue(isinstance(row[key], list) and all(isinstance(v, str) and v.strip() for v in row[key]))
            names = [name for group in ("CMOS", "TTL", "Other") for name in row["GottenItemsMN_" + group]]
            for name in names:
                if "LatinPartNumber" in item:
                    self.assertTrue(set(name.split("/")) <= {item["PartNumber"], item["LatinPartNumber"],
                                                            *item.get("Aliases", [])})
            self.assertTrue(names and len(names) == len(set(names)) and not seen.intersection(names))
            seen.update(names)
            makers = row["GottenItemsMaker"]
            self.assertTrue(isinstance(makers, dict) and set(makers) <= set(names))
            for labels in makers.values():
                self.assertTrue(isinstance(labels, list) and labels and
                                all(isinstance(label, str) and label.strip() for label in labels))
            checks = row["GottenItemsCheck"]
            self.assertTrue(set(checks) == set(names))
            for name, check in checks.items():
                self.assertTrue(set(check["SubRarity"]) == set(makers.get(name, ["(未特定)"])))
                self.assertTrue(all(v in RARITIES or v is None for v in check["SubRarity"].values()))
                state, caution = check["ItemState"], check["FakeCaution"]
                self.assertTrue(state in ("photo", "owner", "received"))
                self.assertTrue(caution is None or type(caution) is bool)
                confirmed = True if state in ("photo", "owner") and caution is False else None
                self.assertIs(check["isConfirmated"], confirmed)
                # 旧台帳には写真特定済みでも個数が記録されていない行がある。
                if "PhotoCount" in check:
                    self.assertEqual(state, "photo")
                if "OwnerCount" in check:
                    self.assertIn(state, ("owner", "photo"))
                for key in ("PhotoCount", "OwnerCount"):
                    if key in check:
                        self.assertTrue(type(check[key]) is int and check[key] > 0)
            flags = [c["FakeCaution"] for c in checks.values()]
            self.assertIs(row["FakeCaution"], True if True in flags else None if None in flags else False)
            complete = all(c["isConfirmated"] is True for c in checks.values())
            self.assertIs(row["isConfirmated"], True if complete else None)
