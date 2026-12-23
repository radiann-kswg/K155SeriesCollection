<a href="https://github.com/radiann-kswg/LustrousTechnica_Instrument"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/LustrousTechnica-Instrument-light.svg"><img src="docs/brand/LustrousTechnica-Instrument.svg" alt="LustrousTechnica Instrument" width="64" align="right"></picture></a>

# K1SeriesCollection

キリル文字のロジック IC を、原綴り、ラテン表記、74 系の対応番号から探せます。[型番一覧](usage/index.md) · [互換ロジックの比較](usage/checklist.md) · [台帳の作り方](getstarting.example/README.md)

| キリル型番 | ラテン表記 | 74 系との対応 | 照合時の注意 |
|---|---|---|---|
| [К1ЛР551](usage/parts/К1ЛР551/К1ЛР551.md) | K1LR551 | [74x50](usage/checklist.md#74x50) | 資料は後継表記の К155ЛР1。旧刻印の扱いを確認する。 |
| [К131ЛР3](usage/parts/К131ЛР3/К131ЛР3.md) | K131LR3 | [74x53](usage/checklist.md#74x53) | 対応候補は 74H53。標準 7453 の配線を流用しない。 |
| [К155ИД1](usage/parts/К155ИД1/К155ИД1.md) | K155ID1 | [74x141](usage/checklist.md#74x141) | ラテン表記は英字 I。旧管理番号の数字 1 と区別する。 |

表のリンクは機能を比べるためのものです。電気的な置き換えには、実型番・製造元・世代・外形ごとに端子と定格を確認してください。収録範囲は [74 系の照合記録](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/work-in-progress/2026-12-08_compatible_part_numbers.md)から始めています。網羅的なシリーズ一覧ではありません。

## 型番を登録する

[公開マスター](overview/K1_series_ic_overview.json)に1型番1行を置きます。原綴りの数字列を数値として並べます。

- `PartNumber` はキリル文字の原綴り（先頭は К、U+041A）、`LatinPartNumber` はラテン転写（先頭は K、U+004B）。見た目が同じ文字を機械的に置換しません。
- `Aliases` は確認できた別表記・旧管理番号です。新旧の対応を `CompatibilityNotes` に記録し、同じ部品を別の行に重ねて登録しません。
- `CompatiblePartNumbers` は 7400SeriesCollection への機能上の対応です。74 系の同名欄にも K1 の原綴りを入れ、双方を検査します。入手履歴と査定は各系列で独立しています。
- `Verified` はメーカー資料で分類、日英の説明、回路数とピン数を確認したときに true とします。[出典](datasheets/K1_sources.json)の `ReferenceOnly: true` は照合の手がかりです。参考資料のハッシュ一致だけでは確認済みにしません。
- `isDIP` は DIP がある場合 true、類似外形のみなら null、どちらも存在しない場合 false、未確認なら省略します。`Rarity` は[査定手順](docs/rarity.md)を参照してください。`FakeCaution` の省略と null は未判定です。

## 更新と検査

Python 3.10 以上で、リポジトリ直下から実行します。

```sh
python scripts/check_overview.py
python scripts/sync_collection.py
python scripts/check_datasheet_sources.py
python -m unittest discover -s scripts
```

マスターや出典から型番ページ、分類別 JSON、資料の収集状況を作り直す場合は `python scripts/sync_collection.py --apply` の後に検査を繰り返します。PDF を手元で照合する場合は `python scripts/check_datasheet_sources.py --cached`、取得を伴う場合は `--download` を使います。PDF は Git 管理外です。

隣に 7400SeriesCollection がある場合は次も実行します。2行目は非公開台帳がある場合のみ使用します。

```sh
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
python ../7400SeriesCollection/scripts/ledger_rarity.py .
```

[作業の指針](AGENTS.md) · [変更記録](work-in-progress/) · [ライセンス](LICENSE) · [会話設定の利用条件](ROLEPLAY-LICENSE.md) · [紋章の利用条件](docs/brand/README.md)
