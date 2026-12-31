"""マスターと出典から分類・収集状況・型番別の入口を生成する。既定は差分検査。"""
import argparse
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urldefrag, urlsplit

from check_overview import BASE_DIR, OVERVIEW, check, names

ROOT = Path(BASE_DIR)
SOURCES = ROOT / "datasheets/K1_sources.json"
STATUS = Path("datasheets/K1_series_ic_datasheet_collection_status.json")
PENDING = "_unverified"


def read(path):
    return Path(path).read_text(encoding="utf-8")


def formatted(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def load():
    items = json.loads(read(OVERVIEW))
    records = json.loads(read(SOURCES))
    errors = check(items)
    for path, data in [(OVERVIEW, items), (SOURCES, records)]:
        if read(path) != formatted(data):
            errors.append(f"{Path(path).name} の書式が不一致")
    if errors:
        raise ValueError("\n".join(errors))
    sources = validate(items, records)
    return items, sources


def validate_guide(name, guide):
    if not isinstance(guide, dict) or not isinstance(guide.get("Note"), str) or not guide["Note"].strip():
        raise ValueError(f"{name} 資料の要点が空")
    confidence = guide.get("Confidence")
    if type(confidence) is not int or not 85 <= confidence <= 100:
        raise ValueError(f"{name} 読み取り信頼度を確認")
    pages = guide.get("Pages")
    if not isinstance(pages, dict) or not pages or any(
            not label.strip() or type(n) is not int or n < 1 for label, n in pages.items()):
        raise ValueError(f"{name} PDFの項目名とページ番号を確認")
    printed = guide.get("PrintedPages", {})
    if not isinstance(printed, dict) or any(
            n not in {str(p) for p in pages.values()} or not isinstance(value, str) or not value.strip()
            for n, value in printed.items()):
        raise ValueError(f"{name} 印刷ページとPDFページの対応を確認")


def validate(items, records):
    index = {}
    parts = {item["PartNumber"]: names(item) for item in items}
    seen = set()
    for row in records:
        pn = row["PartNumber"]
        if pn not in parts or pn in index or not row["Sources"]:
            raise ValueError(f"{pn} 出典の型番が未登録・重複、または空")
        index[pn] = row["Sources"]
        for s in row["Sources"]:
            if type(s.get("ReferenceOnly", False)) is not bool:
                raise ValueError(f"{pn} 参考資料の区分を確認")
            web = s.get("Format") == "HTML"
            if s.get("Format", "PDF") not in ("PDF", "HTML") or (web and not s.get("ReferenceOnly")):
                raise ValueError(f"{pn} HTML は参考資料に限定")
            fields = ("DocumentId", "ExactPartNumber") if web else ("Manufacturer", "ExactPartNumber")
            if not s.get("ReferenceOnly"):
                fields += ("Package", "DocumentId", "Revision")
            for field in fields:
                if not isinstance(s.get(field), str) or not s[field].strip():
                    raise ValueError(f"{pn} {field} が空")
            name = s["ExactPartNumber"]
            if name in seen:
                raise ValueError(f"{name} 出典の実型番が重複")
            seen.add(name)
            url = urlsplit(s["Url"])
            if url.scheme != "https" or not url.hostname:
                raise ValueError(f"{name} 出典URLを確認")
            if not web and not re.fullmatch("[0-9a-f]{64}", s.get("Sha256", "")):
                raise ValueError(f"{name} SHA-256を確認")
            date.fromisoformat(s["AccessedOn"])
            if s.get("ReferenceOnly"):
                if name not in parts[pn]:
                    raise ValueError(f"{pn} 参考資料と原綴り・別表記の対応を確認")
                if "ReadingGuide" in s:
                    validate_guide(name, s["ReadingGuide"])
            else:
                validate_guide(name, s.get("ReadingGuide"))
    for item in items:
        pn = item["PartNumber"]
        if item.get("ReferenceFunction") and pn not in index:
            raise ValueError(f"{pn} 比較用の機能名に出典なし")
        if item["Verified"] and not any(
                not s.get("ReferenceOnly") and s["Package"] == f'DIP-{item["Pins"]}' for s in index.get(pn, [])):
            raise ValueError(f"{pn} 照合済みのピン数に対応する DIP 出典なし")
    if list(index) != [item["PartNumber"] for item in items if item["PartNumber"] in index]:
        raise ValueError("出典をマスターの型番順に並べてください")
    return index


def source_lines(source):
    if source.get("ReferenceOnly"):
        yield (f"[{source['ExactPartNumber']} の参考資料]({source['Url']})"
               f"（{source.get('DocumentId') or '資料番号未確認'}、参照日 {source['AccessedOn']}）")
        yield ""
        if "ReadingGuide" in source:
            guide = source["ReadingGuide"]
            yield f"{guide['Note']}（読み取り信頼度 {guide['Confidence']}%）"
            yield ""
        yield "個別データシートの照合は未完了です。端子や定格の確定には使えません。"
        yield ""
        return
    yield (f"{source['Manufacturer']} **`{source['ExactPartNumber']}`**（{source['Package']}） · "
           f"[{source['DocumentId']}]({source['Url']})　{source['Revision']}")
    yield ""
    guide = source["ReadingGuide"]
    links = []
    url = urldefrag(source["Url"]).url
    for label, n in guide["Pages"].items():
        printed = guide.get("PrintedPages", {}).get(str(n))
        location = f"PDF {n} 頁" + (f"、印刷 {printed} 頁" if printed else "")
        links.append(f"[{label}（{location}）]({url}#page={n})")
    yield " · ".join(links)
    yield ""
    yield guide["Note"]
    yield ""
    yield f"参照日 {source['AccessedOn']} · 読み取り信頼度 {guide['Confidence']}%"
    yield ""


def provisional_parts():
    """査定表の経路が「海外」の型番は日本向け販売条件が未確認。"""
    table = read(ROOT / "docs/rarity.md")
    return set(re.findall(r"^\| (\w+) \| [^|\n]+ \| 海外 \|", table, re.MULTILINE))


def outputs(items, sources):
    provisional = provisional_parts()
    groups = defaultdict(list)
    status = []
    usage = ["# キリル型番のロジック IC 一覧", "",
             "[収録範囲](../README.md) · [照合手順](checklist.md) · [レア度の根拠](../docs/rarity.md)", "",
             "機能は比較用の概略です。資料照合未完の型番は、端子・定格・置換可否を個別に確認してください。", "",
             "※ は日本向け小口販売が未確認の暫定評価です。略号に + がなくても生産継続を保証しません。", "",
             "| キリル型番 | ラテン表記 | 機能の目安 | 74 系の対応 | 別表記・旧管理番号 | 資料照合 | レア度 |", "|---|---|---|---|---|---|---|"]
    for item in items:
        pn = item["PartNumber"]
        refs = sources.get(pn, [])
        makers = {s["ExactPartNumber"]: s["Manufacturer"] for s in refs if s.get("Format") != "HTML"}
        status.append({"PartNumber": pn, "GottenItems_MakerOfDataSheet": makers})
        category = item["Category"] if item["Verified"] else PENDING
        groups[category].append(item)
        desc = item["Description_JP"] if item["Verified"] else item.get("ReferenceFunction", "—")
        verification = "照合済み" if item["Verified"] else "資料照合未完"
        pins = item["Pins"] if item["Verified"] else "—"
        rarity = "Unknown(-)" if item["Rarity"] is None else item["Rarity"] or "未判定"
        latin = item["LatinPartNumber"]
        aliases = "、".join(item.get("Aliases", [])) or "—"
        numbers = item.get("CompatiblePartNumbers", [])
        related = "、".join(f"[{n}](checklist.md#{n})" for n in numbers) or "—"
        comparison = "、".join(f"[{n}](../../checklist.md#{n})" for n in numbers) or "—"
        tentative = pn in provisional and bool(item["Rarity"])
        label = f"{rarity} ※" if tentative else rarity
        note = "（暫定・日本向け小口販売は未確認）" if tentative else ""
        usage.append(f"| [{pn}](parts/{pn}/{pn}.md) | {latin} | {desc} | {related} | {aliases} | {verification} | {label} |")
        page = [f"# {pn}　{latin}", "", f"レア度 **{rarity}**{note} · [全型番](../../index.md) · "
                f"[分類別 JSON](../../../overview/categories/{category}.json) · "
                "[照合手順](../../checklist.md) · [レア度の根拠](../../../docs/rarity.md)", "",
                f"- 別表記・旧管理番号　{aliases}", f"- 74 系の対応　{comparison}",
                f"- 機能　{desc}（{verification}）", "", item.get("CompatibilityNotes", ""), ""]
        if item.get("FakeCaution") is True:
            page += ["**贋作注意**　刻印と入手経路を確認してください。", ""]
        if item["Verified"]:
            page += [f"{item['Description']} · {pins} ピン · {item['Units']} 回路", ""]
        page += ["## 参照資料" if refs else "資料未登録", ""]
        for source in refs:
            page.extend(source_lines(source))
        yield Path(f"usage/parts/{pn}/{pn}.md"), "\n".join(page).rstrip() + "\n"
    yield STATUS, formatted(status)
    for category, group in groups.items():
        yield Path(f"overview/categories/{category}.json"), formatted(group)
    yield Path("usage/index.md"), "\n".join(usage) + "\n"


def sync(base, items, sources, apply=False):
    files = dict(outputs(items, sources))
    stale = []
    for path, content in files.items():
        target = base / path
        if target.exists() and read(target) == content:
            continue
        stale.append(path)
        if apply:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
    extra = [p.relative_to(base) for p in (base / "overview/categories").glob("*.json")
             if p.relative_to(base) not in files]
    extra.extend(p.relative_to(base) for p in (base / "usage/parts").glob("*/*.md")
                 if p.stem == p.parent.name and p.relative_to(base) not in files)
    for path in extra:
        print(f"旧生成物を確認してください　{path}")
    for path in stale:
        print("更新" if apply else "要更新", path)
    return bool(extra or (stale and not apply))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="生成対象を更新する")
    args = parser.parse_args()
    raise SystemExit(sync(ROOT, *load(), apply=args.apply))
