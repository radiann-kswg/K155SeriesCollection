"""K1 系の公開マスターを検査する。"""
import argparse
import json
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OVERVIEW = os.path.join(BASE_DIR, "overview", "K1_series_ic_overview.json")
PLAN_RARITIES = {
    "plan_normal_or_lower": {"Commons", "Normal", "Normal+"},
    "plan_rare": {"Rare"},
    "plan_maniac": {"SuperRare", "Abolition(R+)", "Maniac(SR+)"},
    "wishlist_very_nerd": {"ManiacRare(SSR)", "VeryNerd(UR)"},
    "wishlist_legendary_nerd": {"LegendaryNerd(LU)", "Archived(XU)"},
}
RARITIES = set().union(*PLAN_RARITIES.values())
# 資料で確認した数字始まりと接頭辞のみ許可。数字だけの別系列は含めない。
PART_RE = re.compile(
    r"(?:К[А-ЯЁ]*(?:1[0-9]*|531|533|555|561|580|589)|"
    r"И?(?:130|133|530|533|564|589|1526|153[013]|1554|1564|1594)|[НМ](?:133|530|533)|Р531)"
    r"[А-ЯЁ]+[0-9]+[А-ЯЁ0-9]*")
LATIN_RE = re.compile(
    r"(?:K[A-Z]*(?:1[0-9]*|531|533|555|561|580|589)|"
    r"I?(?:130|133|530|533|564|589|1526|153[013]|1554|1564|1594)|[NM](?:133|530|533)|R531)"
    r"[A-Z]+[0-9]+[A-Z0-9]*")
LEGACY_RE = re.compile(r"K1x[0-9A-Z]+")
SEVEN_RE = re.compile(r"74x[0-9]+[A-Z]*")


def names(item):
    return [item["PartNumber"], item["LatinPartNumber"], *item.get("Aliases", [])]


def crossref(items, seven):
    expected = {(r["PartNumber"], other) for r in items for other in r.get("CompatiblePartNumbers", [])}
    actual = set()
    errors = []
    for row in seven:
        for number in row.get("CompatiblePartNumbers", []):
            if not isinstance(number, str):
                errors.append("互換番号の型を確認")
                continue
            if not (re.search("[А-ЯЁ]", number) or number.startswith("K") or LATIN_RE.fullmatch(number)):
                continue
            pair = (number, row["PartNumber"])
            if pair in actual:
                errors.append(f"74 系側の重複 {pair}")
            actual.add(pair)
    for pair in sorted(expected - actual):
        errors.append(f"K1 側だけの対応 {pair}")
    for pair in sorted(actual - expected):
        errors.append(f"74 系側だけの対応 {pair}")
    return errors


def check(items):
    if not isinstance(items, list) or not items:
        return ["マスターには型番の配列が必要"]
    errors = []
    seen = set()
    previous = None
    for item in items:
        part = item.get("PartNumber") if isinstance(item, dict) else None
        if not isinstance(part, str) or not PART_RE.fullmatch(part):
            errors.append(f"{part!r}: 汎用型番の表記または対象系列を確認")
            continue
        latin = item.get("LatinPartNumber")
        aliases = item.get("Aliases", [])
        if not isinstance(latin, str) or not LATIN_RE.fullmatch(latin) or not isinstance(aliases, list):
            errors.append(f"{part}: ラテン表記・別表記を確認")
            continue
        if re.findall(r"[0-9]+", latin) != re.findall(r"[0-9]+", part):
            errors.append(f"{part}: 原綴りとラテン表記で数字が不一致")
        for key in names(item):
            if not isinstance(key, str) or not any(rx.fullmatch(key) for rx in (PART_RE, LATIN_RE, LEGACY_RE)):
                errors.append(f"{part}: 別表記の形式を確認")
            elif key in seen:
                errors.append(f"{part}: 型番・別表記が重複")
            else:
                seen.add(key)
        refs = item.get("CompatiblePartNumbers", [])
        if (not isinstance(refs, list) or any(not isinstance(p, str) or not SEVEN_RE.fullmatch(p) for p in refs)
                or len(refs) != len(set(refs))):
            errors.append(f"{part}: 74 系の対応を確認")
        order = [int(t) if t.isdigit() else t for t in re.split(r"([0-9]+)", part)]
        if previous is not None and order <= previous:
            errors.append(f"{part}: 重複または並び順を確認")
        previous = order
        rarity = item.get("Rarity")
        if "Rarity" not in item:
            errors.append(f"{part}: Rarity が未記入")
        elif rarity is None:
            if item.get("Verified") is not False:
                errors.append(f"{part}: Rarity の null は機能未照合のときのみ有効")
        elif not isinstance(rarity, str) or (rarity and rarity not in RARITIES):
            errors.append(f"{part}: Rarity を確認")
        if item.get("FakeCaution") is not None and type(item["FakeCaution"]) is not bool:
            errors.append(f"{part}: FakeCaution の三値を確認")
        if (item.get("isDIP") is not None and type(item["isDIP"]) is not bool) or type(item.get("Verified")) is not bool:
            errors.append(f"{part}: DIP 品の存在と照合状態を確認")
        if "ReferenceFunction" in item:
            label = item["ReferenceFunction"]
            if not isinstance(label, str) or not label.strip() or any(c in label for c in "|\r\n"):
                errors.append(f"{part}: 比較用の機能名を確認")
        if item.get("Verified"):
            for key in ("Description", "Description_JP"):
                if not isinstance(item.get(key), str) or not item[key].strip():
                    errors.append(f"{part}: {key} が空")
            if not re.fullmatch(r"[0-9]{2}_[a-z0-9_]+", str(item.get("Category"))):
                errors.append(f"{part}: 分類名を確認")
            for key in ("Pins", "Units"):
                value = item.get(key)
                if type(value) is not int or value < 1 or (key == "Pins" and value % 2):
                    errors.append(f"{part}: {key} を確認")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--crossref", help="7400SeriesCollection のマスター")
    args = parser.parse_args()
    with open(OVERVIEW, encoding="utf-8") as stream:
        text = stream.read()
    items = json.loads(text)
    errors = check(items)
    if text != json.dumps(items, indent=2, ensure_ascii=False) + "\n":
        errors.append("マスターの JSON 書式が不一致")
    if args.crossref and not errors:
        with open(args.crossref, encoding="utf-8") as stream:
            errors += crossref(items, json.load(stream))
        if not errors:
            print("74 系との対応", sum(len(i.get("CompatiblePartNumbers", [])) for i in items), "組一致")
    if errors:
        sys.exit("\n".join(errors))
    print(f"{len(items)} 件（照合済み {sum(i['Verified'] for i in items)} 件、"
          f"レア度あり {sum(bool(i['Rarity']) for i in items)} 件）")
