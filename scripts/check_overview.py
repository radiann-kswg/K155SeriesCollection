"""汎用 DIP の公開マスターを検査する。"""
import json
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OVERVIEW = os.path.join(BASE_DIR, "overview", "various_dip_series_ic_overview.json")
PLAN_RARITIES = {
    "plan_normal_or_lower": {"Commons", "Normal", "Normal+"},
    "plan_rare": {"Rare"},
    "plan_maniac": {"SuperRare", "Abolition(R+)", "Maniac(SR+)"},
    "wishlist_very_nerd": {"ManiacRare(SSR)", "VeryNerd(UR)"},
    "wishlist_legendary_nerd": {"LegendaryNerd(LU)"},
}
RARITIES = set().union(*PLAN_RARITIES.values())
PART_RE = re.compile(r"(?=.*[0-9])[A-Z0-9]+(?:-[A-Z0-9]+)*")
EXCLUDED = re.compile(r"40[0-9]{2,3}|45[0-9]{2}|74[A-Z]+[0-9]+|74[0-9]{2,3}|(?:COM|LPT)[0-9]")


def check(items):
    if not isinstance(items, list) or not items:
        return ["マスターには型番の配列が必要"]
    errors = []
    previous = None
    for item in items:
        part = item.get("PartNumber") if isinstance(item, dict) else None
        if not isinstance(part, str) or not PART_RE.fullmatch(part) or EXCLUDED.fullmatch(part):
            errors.append(f"{part!r}: 汎用型番の表記または対象系列を確認")
            continue
        order = (0, int(part)) if part.isdigit() else (1, part)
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
        if item.get("isDIP") is not True or type(item.get("Verified")) is not bool:
            errors.append(f"{part}: DIP 品の存在と照合状態を確認")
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
    with open(OVERVIEW, encoding="utf-8") as stream:
        text = stream.read()
    items = json.loads(text)
    errors = check(items)
    if text != json.dumps(items, indent=2, ensure_ascii=False) + "\n":
        errors.append("マスターの JSON 書式が不一致")
    if errors:
        sys.exit("\n".join(errors))
    print(f"{len(items)} 件（照合済み {sum(i['Verified'] for i in items)} 件、"
          f"レア度あり {sum(bool(i['Rarity']) for i in items)} 件）")
