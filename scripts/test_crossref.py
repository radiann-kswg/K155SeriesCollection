"""原綴りと別表記、両マスターの相互参照を架空のデータで検査する。"""
import unittest

from check_overview import check, crossref


class CrossRefTest(unittest.TestCase):
    def setUp(self):
        self.row = dict(PartNumber="К199ЛА9", LatinPartNumber="K199LA9",
                        CompatiblePartNumbers=["74x99"], Verified=False, Rarity="")
        self.seven = [dict(PartNumber="74x99", CompatiblePartNumbers=["К199ЛА9", "4099"])]

    def test_original_script_and_unique_aliases(self):
        self.assertEqual(check([self.row]), [])
        for bad in ("K199ЛА9", "К199LA9", "К199ЛА９", "74x99", "../К199ЛА9", "К1", None):
            self.assertTrue(check([dict(self.row, PartNumber=bad)]))
        self.assertTrue(check([dict(self.row, LatinPartNumber="K199LA8")]))
        self.assertTrue(check([self.row, dict(self.row, PartNumber="К199ЛБ9")]))
        self.assertTrue(check([dict(self.row, Aliases=["К199ЛА9"])]))
        self.assertTrue(check([dict(self.row, CompatiblePartNumbers=["74x99", "74x99"])]))

    def test_both_directions_and_legacy_keys(self):
        self.assertEqual(crossref([self.row], self.seven), [])
        self.assertTrue(crossref([self.row], []))
        self.assertTrue(crossref([], self.seven))
        for keys in (["K1x99LA9"], ["К199ЛА9", "К199ЛА9"], ["К199ЛА9", "K199LA9"]):
            self.assertTrue(crossref([self.row], [dict(self.seven[0], CompatiblePartNumbers=keys)]))

    def test_extended_series_and_unprefixed_numbers(self):
        for part, latin in [("133ЛА3", "133LA3"), ("КР531АП3", "KR531AP3"),
                            ("КР1533ИР23", "KR1533IR23"), ("К561ИЕ8", "K561IE8")]:
            row = dict(self.row, PartNumber=part, LatinPartNumber=latin)
            link = dict(self.seven[0], CompatiblePartNumbers=[part, "4002", "8212"])
            self.assertEqual(check([row]), [])
            self.assertEqual(crossref([row], [link]), [])
            self.assertTrue(crossref([], [link]))
        for part in ("8212", "133LA3", "533ЛA3", "К5550ЛА3"):
            self.assertTrue(check([dict(self.row, PartNumber=part)]))

    def test_catalog_families(self):
        for cyr, latin in [("КМ155ЛП8", "KM155LP8"), ("К555ЛА3", "K555LA3")]:
            self.assertEqual(check([dict(self.row, PartNumber=cyr, LatinPartNumber=latin)]), [])
        for cyr, latin in [("К5550ЛА3", "K5550LA3"), ("К555ЛA3", "K555LA3")]:
            self.assertTrue(check([dict(self.row, PartNumber=cyr, LatinPartNumber=latin)]))
