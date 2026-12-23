"""照合と査定が済んだ DIP から、手元の入手履歴にない汎用型番を表示する。"""
import json
import sys

from sync_collection import ROOT, load


def candidates(items, history):
    acquired = {row["PartNumber"] for row in history}
    for item in items:
        if item["Verified"] and item["Rarity"] and item["PartNumber"] not in acquired:
            yield item


if __name__ == "__main__":
    path = ROOT / "getstarting/K1_series_ic_collection_acquisition_history.json"
    if not path.is_file():
        sys.exit("手元の入手履歴がありません。getstarting.example/README.md を参照してください。")
    history = json.loads(path.read_text(encoding="utf-8"))
    items, sources = load()
    print("汎用型番", "レア度", "機能", "DIPの実型番例", sep="\t")
    for item in candidates(items, history):
        pn = item["PartNumber"]
        example = next(s["ExactPartNumber"] for s in sources[pn] if not s.get("ReferenceOnly") and s["Package"] == f'DIP-{item["Pins"]}')
        print(pn, item["Rarity"], item["Description_JP"], example, sep="\t")
