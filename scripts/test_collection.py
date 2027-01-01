import hashlib
import json
import tempfile
import unittest
import re
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from check_datasheet_sources import verify, verify_pages
from check_overview import PLAN_RARITIES, check
from sync_collection import ROOT, STATUS, load, outputs, sync, validate


class CollectionTest(unittest.TestCase):
    def setUp(self):
        self.items, self.sources = load()

        self.verified = dict(self.items[0], Verified=True, isDIP=True, Pins=14, Units=1,
                             Category="01_example", Description="Example", Description_JP="例")
        self.source = dict(ExactPartNumber=self.verified["PartNumber"], ReferenceOnly=False,
                           Url="https://example.org/test.pdf", AccessedOn="2026-12-30", Sha256="0" * 64,
                           Manufacturer="EXAMPLE", Package="DIP-14", DocumentId="EXAMPLE", Revision="A",
                           ReadingGuide={"Note": "例", "Pages": {"端子": 1}, "Confidence": 90})

    def test_part_numbers(self):
        self.assertEqual([], check(self.items))
        self.assertTrue(check(self.items[::-1]))
        self.assertTrue(check(self.items * 2))
        for pn in ("", "NE５５５", "ne555", "../6264", "COM1", "74HC00", "74X141", "4011", 6264):
            with self.subTest(pn=pn):
                self.assertTrue(check([dict(self.items[0], PartNumber=pn)]))

    def test_master_fields(self):
        for key, value in [("Pins", True), ("Pins", 7), ("Units", 0), ("FakeCaution", 1),
                           ("Category", "../"), ("isDIP", 1), ("Verified", 1), ("Description", " ")]:
            with self.subTest(key=key):
                self.assertTrue(check([dict(self.verified, **{key: value})]))

    def test_rarity_scale(self):
        bands = [
            {"Commons", "Normal", "Normal+"}, {"Rare"},
            {"SuperRare", "Abolition(R+)", "Maniac(SR+)"},
            {"ManiacRare(SSR)", "VeryNerd(UR)"}, {"LegendaryNerd(LU)", "Archived(XU)"},
        ]
        self.assertEqual(list(PLAN_RARITIES.values()), bands)
        for value in set.union(*bands) | {""}:
            self.assertEqual(check([dict(self.verified, Rarity=value)]), [])
        for value in ("Common", "SSR", None, False):
            self.assertTrue(check([dict(self.verified, Rarity=value)]))

    def test_unknown_rarity(self):
        item = dict(PartNumber="К199ЛА9", LatinPartNumber="K199LA9", Verified=False)
        self.assertEqual(check([dict(item, Rarity=None)]), [])
        self.assertTrue(check([item]))
        for value in ("Unknown(-)", "null", False):
            self.assertTrue(check([dict(item, Rarity=value)]))

    def test_rarity_display(self):
        for value, label in [(None, "Unknown(-)"), ("", "未判定")]:
            item = dict(self.items[0], Verified=False, Rarity=value)
            pn = item["PartNumber"]
            files = dict(outputs([item], {}))
            self.assertIn(f"| {label} |", files[Path("usage/index.md")])
            self.assertIn(f"**{label}**", files[Path(f"usage/parts/{pn}/{pn}.md")])
            self.assertEqual(json.loads(files[Path("overview/categories/_unverified.json")]), [item])

    def test_rarity_evidence(self):
        evidence = (ROOT / "docs/rarity.md").read_text(encoding="utf-8").splitlines()
        index = (ROOT / "usage/index.md").read_text(encoding="utf-8").splitlines()
        for item in self.items:
            pn = item["PartNumber"]
            rating = item["Rarity"]
            label = "Unknown(-)" if rating is None else rating or "未判定"
            rows = [line for line in evidence if line.startswith(f"| {pn} |")]
            self.assertEqual(len(rows), 1, pn)
            _, grade, route, _, reason = rows[0].strip("|").split(" | ")
            self.assertEqual(grade, label, pn)
            self.assertTrue(reason.strip(), pn)
            self.assertNotRegex(rows[0], r"\d\s*(?:₽|UAH|р\.|руб|грн|Kč|円|USD|EUR|[$€¥])", pn)  # 表示価格は載せない
            self.assertIn(route, {"国内", "日本向け", "海外", "保留"}, pn)
            self.assertEqual(route == "保留", not rating, pn)
            tentative = route == "海外"
            entry = next(line for line in index if f"[{pn}]" in line)
            self.assertTrue(entry.endswith(f"| {label}{' ※' if tentative else ''} |"), pn)
            page = (ROOT / f"usage/parts/{pn}/{pn}.md").read_text(encoding="utf-8")
            self.assertIn(f"**{label}**", page)
            self.assertEqual("暫定・日本向け小口販売は未確認" in page, tentative, pn)

    def test_verified_package(self):
        item = self.verified
        pn = item["PartNumber"]
        ref = self.source
        validate([item], [{"PartNumber": pn, "Sources": [ref]}])
        for source in (self.sources[pn][0], dict(ref, Package="DIP-8"), dict(ref, ReadingGuide=None)):
            with self.assertRaises(ValueError):
                validate([item], [{"PartNumber": pn, "Sources": [source]}])

    def test_partition_and_sources(self):
        files = dict(outputs(self.items, self.sources))
        groups = [i for path, text in files.items() if path.parent == Path("overview/categories")
                  for i in json.loads(text)]
        self.assertCountEqual(self.items, groups)
        self.assertEqual([i["PartNumber"] for i in self.items],
                         [i["PartNumber"] for i in json.loads(files[STATUS])])
        for path, expected in files.items():
            self.assertEqual((ROOT / path).read_text(encoding="utf-8"), expected, path)

    def test_unverified(self):
        item = dict(self.items[0], Verified=False, Description_JP="非表示の仮説")
        pages = dict(outputs([item], {}))
        self.assertIn(Path("overview/categories/_unverified.json"), pages)
        self.assertIn("資料照合未完", pages[Path("usage/index.md")])
        for path, text in pages.items():
            if path.suffix == ".md":
                self.assertNotIn("非表示の仮説", text)
        with self.assertRaises(ValueError):
            validate([dict(item, Verified=True)], [])

    def test_sources(self):
        pn = next(p for p, refs in self.sources.items() if "Sha256" in refs[0])
        record = {"PartNumber": pn, "Sources": self.sources[pn]}
        with self.assertRaises(ValueError):
            validate(self.items, [record, record])
        with self.assertRaises(ValueError):
            validate(self.items, [dict(record, PartNumber="49999")])
        with self.assertRaises(ValueError):
            validate(self.items, [dict(record, Sources=[dict(record["Sources"][0], Sha256="")])])

    def test_hash_and_format(self):
        data = b"%PDF-test"
        expected = hashlib.sha256(data).hexdigest()
        verify(data, expected)
        with self.assertRaises(ValueError):
            verify(data + b"x", expected)
        with self.assertRaises(ValueError):
            verify(b"html", hashlib.sha256(b"html").hexdigest())

    def test_web_references_are_not_datasheets(self):
        item = self.items[0]
        pn = item["PartNumber"]
        ref = dict(Format="HTML", ExactPartNumber=pn, ReferenceOnly=True,
                   Url="https://example.org/index", DocumentId="型番索引", AccessedOn="2026-12-23")
        record = dict(PartNumber=pn, Sources=[ref])
        files = dict(outputs([item], validate([item], [record])))
        self.assertEqual(json.loads(files[STATUS])[0]["GottenItems_MakerOfDataSheet"], {})
        self.assertIn("型番索引", files[Path(f"usage/parts/{pn}/{pn}.md")])
        for bad in (dict(ReferenceOnly=False), dict(Format="other"), dict(DocumentId=""),
                    dict(Url="file:///a"), dict(ExactPartNumber="К155ЛР2")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                validate([item], [dict(record, Sources=[dict(ref, **bad)])])
        with self.assertRaises(ValueError):
            validate([self.verified], [record])

    def test_function_summary_requires_a_reference(self):
        item = dict(self.items[0], ReferenceFunction="NAND")
        with self.assertRaises(ValueError):
            validate([item], [])
        for bad in (None, "", "a|b", "a\nb"):
            self.assertTrue(check([dict(item, ReferenceFunction=bad)]))

    def test_reading_guides(self):
        files = dict(outputs(self.items, self.sources))
        for pn, sources in self.sources.items():
            page = files[Path(f"usage/parts/{pn}/{pn}.md")]
            with self.subTest(pn=pn):
                for source in sources:
                    if source.get("ReferenceOnly"):
                        self.assertIn("参考資料", page)
                        self.assertIn(source["Url"], page)
                        continue
                    guide = source["ReadingGuide"]
                    self.assertIn(guide["Note"], page)
                    self.assertIn(source["ExactPartNumber"], page)
                    self.assertIn(source["Revision"], page)
                    for label, n in guide["Pages"].items():
                        url = source["Url"].split("#")[0]
                        self.assertIn(f"[{label}（PDF {n} 頁", page)
                        self.assertIn(f"]({url}#page={n})", page)
                        if "#page=" in source["Url"]:
                            self.assertIn(f"印刷 {guide['PrintedPages'][str(n)]} 頁", page)
                self.assertNotRegex(page, r"#page=\d+#page=")

    def test_invalid_guide(self):
        item = self.items[0]
        pn = item["PartNumber"]
        source = self.source
        for fields in [{"Pages": {}}, {"Pages": {"端子": 0}}, {"Pages": {"端子": True}},
                       {"PrintedPages": {"-1": "10"}}, {"Note": ""}, {"Confidence": 84}]:
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                changed = dict(source, ReadingGuide=dict(source["ReadingGuide"], **fields))
                validate([item], [{"PartNumber": pn, "Sources": [changed]}])
        last = max(source["ReadingGuide"]["Pages"].values())
        verify_pages(source, last)
        with self.assertRaises(ValueError):
            verify_pages(source, last - 1)

    def test_sync_preserves_notes_and_reports_orphans(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
            base = Path(tmp)
            self.assertTrue(sync(base, self.items, self.sources))
            self.assertFalse(sync(base, self.items, self.sources, apply=True))
            pn = self.items[0]["PartNumber"]
            note = base / f"usage/parts/{pn}/notes.md"
            note.write_text("note", encoding="utf-8")
            self.assertFalse(sync(base, self.items, self.sources, apply=True))
            self.assertEqual("note", note.read_text(encoding="utf-8"))
            self.assertTrue(sync(base, self.items[1:], self.sources, apply=True))
            self.assertTrue((base / f"usage/parts/{pn}/{pn}.md").exists())

    def test_links(self):
        for folder in ("usage", "docs", "getstarting.example", "work-in-progress", "."):
            paths = (ROOT / folder).glob("*.md" if folder == "." else "**/*.md")
            for path in paths:
                for link in re.findall(r"\]\(([^ )#]+)", path.read_text(encoding="utf-8")):
                    if "://" not in link:
                        if link.startswith("../../7400SeriesCollection/"):
                            url = link.replace("../../7400SeriesCollection/",
                                               "https://github.com/radiann-kswg/7400SeriesCollection/blob/main/")
                            self.assertIn(url, path.read_text(encoding="utf-8"))
                            if not (ROOT.parent / "7400SeriesCollection").is_dir():
                                continue
                        self.assertTrue((path.parent / link).exists(), (path.name, link))
