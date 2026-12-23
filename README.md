<a href="https://github.com/radiann-kswg/LustrousTechnica_Instrument"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/LustrousTechnica-Instrument-light.svg"><img src="docs/brand/LustrousTechnica-Instrument.svg" alt="LustrousTechnica Instrument" width="64" align="right"></picture></a>

# VariousDIPSeriesCollection

SRAM やタイマーなど、DIP パッケージの IC を汎用型番から調べる資料集です。**[型番一覧を開く](usage/index.md)**

| 汎用型番 | 用途 | メーカー資料で照合した例 |
|---|---|---|
| [6264](usage/parts/6264/6264.md) | 8K語 × 8ビットの SRAM | 日立 HM6264BLP-8L · DIP-28 |
| [62256](usage/parts/62256/62256.md) | 32K語 × 8ビットの SRAM | 日立 HM62256BLP-7 · DIP-28 |
| [NE555](usage/parts/NE555/NE555.md) | 単回路のバイポーラタイマー | STMicroelectronics NE555N · DIP-8 |

## 型番の読み方

![NE555N は NE555 で検索し、STMicroelectronics の場合は資料18頁で N と DIP-8 を照合する](docs/design/images/collection_features.png)

[NE555 の資料](usage/parts/NE555/NE555.md)で、末尾の記号を含む実型番を確認できます。

### 同じ型番の外形を比べる

例えば `HM6264BLP-8L` は `6264` で探せます。型番ページでメーカー・末尾記号・外形を照合し、「注文型番と外形」のリンクから資料の該当ページを開いてください。日立の [6264](usage/parts/6264/6264.md) は、同じ28ピンでも BLP と BLSP で端子列の間隔が異なります。

![日立 HM6264BLP-8L は 600 mil、HM6264BLSP-8L は 300 mil。上面から見た比較図](docs/design/images/6264_pitch.png)

[照合手順](usage/checklist.md) · [図の読み方と出典](docs/design/images/README.md)

74 系の実品とその相当品は [7400SeriesCollection](https://github.com/radiann-kswg/7400SeriesCollection)、CMOS 4000 系の実品は [4000SeriesCollection](https://github.com/radiann-kswg/4000SeriesCollection) が対象です。このリポジトリは単独で利用できます。

## 収録範囲と仕様

[公開マスター](overview/various_dip_series_ic_overview.json)は汎用型番ごとに1行、[出典](datasheets/various_dip_sources.json)は同じ並びでメーカー資料を実型番ごとに記録します。

| 項目 | 意味 |
|---|---|
| `PartNumber` | 汎用型番の文字列。数字は数値順、次に英数字を辞書順に並べます。半角大文字・数字・区切りのハイフンを使い、数字を含めます。 |
| `Category` · `Description` · `Description_JP` | 7400 系と共通の機能分類と、英語・日本語の機能説明です。 |
| `isDIP` · `Units` · `Pins` | DIP 品が存在する型番を `true` で収録し、代表品の回路数とピン数を記録します。 |
| `Verified` | 代表品の分類・機能・回路数・ピン数を資料で確認すると `true`。所持、実機動作や他社製品との互換性は判定の対象外です。 |
| `Rarity` | 小口入手性は[共通の10区分](AGENTS.md#レア度の調べ方)で表します。未判定は `""`、機能の裏付けが取れない場合は `null`（`Unknown(-)`）です。[判定と出典](docs/rarity.md)を参照してください。 |
| `FakeCaution` | 贋作注意はレア度と独立した任意の三値で、省略時も未判定です。 |

個人の記録は[入手履歴の雛形](getstarting.example/README.md)に沿って Git 管理外の `getstarting/` に置きます。公開資料の収録件数は所持数とは別です。

## 同じ用途の未入手候補を探す

[分野別の調査記録](work-in-progress/2026-12-17_dip-reference.md)では、英語版 Wikipedia の [LM 系列一覧](https://en.wikipedia.org/wiki/List_of_LM-series_integrated_circuits)、[リニア IC 一覧](https://en.wikipedia.org/wiki/List_of_linear_integrated_circuits)、[EPROM 型番表](https://en.wikipedia.org/wiki/EPROM)などから探した品種を、メーカー資料の該当ページと照合できます。[レア度の根拠](docs/rarity.md)には確認した DIP 品の供給状況と販売店を記載しています。

手元に入手履歴がある場合は、リポジトリ直下で次を実行します。

```sh
python scripts/list_candidates.py
```

資料照合と査定が済んだ型番から、入手履歴にある汎用型番を受領のみのものも含めて除外し、レア度・機能・実型番例を画面に表示します。台帳がない場合は処理を止めます。公開ファイル、入手履歴、購入計画は更新しません。結果を保存する場合も `getstarting/` 内に置いてください。

## 更新と検査

Python 3.10 以上を使います。リポジトリ直下で次を実行すると、公開データ、生成物、リンク、台帳の雛形を検査します。ローカル台帳がない環境ではその検査だけを省略します。

```sh
python scripts/check_overview.py
python scripts/sync_collection.py
python -m unittest discover -s scripts -v
```

マスターや出典の変更後は `python scripts/sync_collection.py --apply` で[分類別 JSON](overview/categories/)、[資料の収集状況](datasheets/various_dip_series_ic_datasheet_collection_status.json)、[目次](usage/index.md)と型番ページを再生成し、上の検査を繰り返します。旧分類や旧型番のファイルは自動削除しません。

資料を照合する場合は `python scripts/check_datasheet_sources.py --download` で取得して SHA-256 を検査します。保存先は Git 管理外の `datasheets/.cache/` です。ページ検査と目視用の書き出しには追加で PyMuPDF が必要です。

```sh
python scripts/check_datasheet_sources.py --cached --check-pages
python scripts/check_datasheet_sources.py --cached --part 6264 --page 2
```

[更新時の指針](AGENTS.md) · [作業記録](work-in-progress/) · [ライセンス](LICENSE) · [SOUL.md の利用条件](ROLEPLAY-LICENSE.md)
