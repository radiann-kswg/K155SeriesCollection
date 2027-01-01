<a href="https://github.com/radiann-kswg/LustrousTechnica_Instrument"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/LustrousTechnica-Instrument-light.svg"><img src="docs/brand/LustrousTechnica-Instrument.svg" alt="LustrousTechnica Instrument" width="64" align="right"></picture></a>

# K155SeriesCollection

[К1802 系の演算用 IC](series-1802/usage/index.md) は別系列です。参照用に `git submodule update --init --recursive series-1802` で取得できます。

**キリル文字の型番を持つソ連・東欧のロジック IC（К155・КМ155・К555・К131・133・533・КР1533 など）を、型番ひとつから調べられる収集データベース。** 原綴り、ラテン表記、74 系の対応番号のどれからでも引けて、小口での入手のしやすさ（レア度）、資料の出典、回路の中身へたどれます。**[型番一覧を開く](usage/index.md)**

![キリル型番ひとつから、型番一覧・互換ロジック・入手しやすさ・資料・型番ごとの頁・回路の中身の 6 つへ同じ番号でたどれる](docs/design/images/collection_features.png)

## どこから調べるか

| 目的 | 入口 |
|---|---|
| 型番で探す | [型番別ページの一覧](usage/index.md) · [分類別 JSON](overview/categories/) · [マスター](overview/K1_series_ic_overview.json) |
| 74 系の番号から探す | [互換ロジックの比較](usage/checklist.md) |
| 入手のしやすさと保留理由を見る | [レア度の査定](docs/rarity.md) |
| 資料の出典をたどる | [出典・参照日・SHA-256](datasheets/K1_sources.json) · [収集状況](datasheets/K1_series_ic_datasheet_collection_status.json) |
| 資料と実品を照合する | [資料照合の手順](usage/checklist.md#資料照合) |
| 回路の中身を読む | [`structures/`](https://github.com/radiann-kswg/K155SeriesStructure)（サブモジュール K155SeriesStructure。トランジスタとゲートの組み方の図と、[型番から頁を引く表](https://github.com/radiann-kswg/K155SeriesStructure/blob/main/parts/README.md)） |
| 個人の入手履歴を付ける | [台帳の作り方](getstarting.example/README.md) |

> **収録状況（2026-12-30）**
>
> | 項目 | 件数 |
> |---|---|
> | 収録している型番 | 1591 |
> | 74 系の対応番号を記録した型番 | 1586 |
> | 参考資料を登録した型番 | 1591 |
> | 分類・機能・回路数・ピン数をメーカー資料で照合した型番 | 0 |
>
> 参考資料は照合の手がかりで、端子や定格の確定には使えません。収録した型番は所持品の一覧ではありません。

74 系の 224 番号から検索できます。追加分は原表の型番表記単位で集計し、うち339件に[専門店・個人市場等での流通に基づく暫定評価](docs/rarity.md)を付けました。[資料間で対応が割れた型番など](work-in-progress/2026-12-30_crossref.md)は照合を保留しました。

## 型番の読み方

![К155ЛА3 を К・155・ЛА・3 に分け、先頭の文字・シリーズ・機能・番号として読む。同じ型番のキリル表記、ラテン表記、74 系の番号を並べた表](docs/design/images/part_number.png)

| キリル型番 | ラテン表記 | 74 系との対応 | 照合時の注意 |
|---|---|---|---|
| [К155ЛА3](usage/parts/К155ЛА3/К155ЛА3.md) | K155LA3 | [74x00](usage/checklist.md#74x00) | 標準 TTL の 7400 と機能を比較する。 |
| [К555ЛА3](usage/parts/К555ЛА3/К555ЛА3.md) | K555LA3 | [74x00](usage/checklist.md#74x00) | 74LS00 と比較する。К155ЛА3 とは別に管理する。 |
| [К155ИД10](usage/parts/К155ИД10/К155ИД10.md) | K155ID10 | [74x145](usage/checklist.md#74x145) | 74154 に対応する [К155ИД3](usage/parts/К155ИД3/К155ИД3.md) と区別する。 |
| [К1ЛР551](usage/parts/К1ЛР551/К1ЛР551.md) | K1LR551 | [74x50](usage/checklist.md#74x50) | 資料は後継表記の К155ЛР1。旧刻印の扱いを確認する。 |
| [К131ЛР3](usage/parts/К131ЛР3/К131ЛР3.md) | K131LR3 | [74x53](usage/checklist.md#74x53) | 対応候補は 74H53。標準 7453 の配線を流用しない。 |
| [К155ИД1](usage/parts/К155ИД1/К155ИД1.md) | K155ID1 | [74x141](usage/checklist.md#74x141) | ラテン表記は英字 I。旧管理番号の数字 1 と区別する。 |

表のリンクは機能を比べるためのものです。電気的な置き換えには、実型番・製造元・世代・外形ごとに端子と定格を確認してください。収録範囲は [74 系の照合記録](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/work-in-progress/2026-12-08_compatible_part_numbers.md)から始めています。網羅的なシリーズ一覧ではありません。

## まず試す

Python 3.10 以上で、リポジトリのルートから実行します。標準ライブラリだけで動きます。

```sh
python scripts/check_overview.py
```

公開マスターの形と並びを検査し、件数（照合済み、レア度あり）を表示します。

回路構造の資料（`structures/`）はサブモジュールです。取得していないときは次を実行します。

```sh
git submodule update --init
```

## 詳しく

<details>
<summary><b>型番の登録</b></summary>

[公開マスター](overview/K1_series_ic_overview.json)に1型番1行を置きます。原綴りの数字列を数値として並べます。

- `PartNumber` はキリル文字の原綴り、`LatinPartNumber` はラテン転写。К（U+041A）は K（U+004B）と転写します。133ЛА3 / 133LA3 など数字始まりの型番や Н・И・М・Р 始まりの表記に К を補いません。
- `Aliases` は確認できた別表記・旧管理番号です。新旧の対応を `CompatibilityNotes` に記録し、同じ部品を別の行に重ねて登録しません。
- `CompatiblePartNumbers` は 7400SeriesCollection への機能上の対応です。74 系の同名欄にも K1 の原綴りを入れ、双方を検査します。入手履歴と査定は各系列で独立しています。
- `ReferenceFunction` は検索用に資料から読み取った機能の概略です。型番ページの「資料照合未完」は個別の端子・定格・外形が未確認であることを示します。
- `Format: "HTML"` は参考資料に限定し、表題・URL・参照日・該当型番を記録します。資料の検査では書式だけを確認し、PDF 収集数から除きます。PDF の照合には SHA-256 を使います。
- `Verified` はメーカー資料で分類、日英の説明、回路数とピン数を確認したときに true とします。[出典](datasheets/K1_sources.json)の `ReferenceOnly: true` は照合の手がかりです。参考資料のハッシュ一致だけでは確認済みにしません。
- `isDIP` は DIP がある場合 true、類似外形のみなら null、どちらも存在しない場合 false、未確認なら省略します。`Rarity` は[査定手順](docs/rarity.md)を参照してください。`FakeCaution` の省略と null は未判定です。
- レア度の更新時は、マスターと[型番別の根拠](docs/rarity.md#型番別の根拠)を揃えます。経路が「海外」の行には、再生成時に一覧で ※、型番ページで日本向け小口販売が未確認である旨を表示します。※ は `Rarity` の値に含めません。

</details>

<details>
<summary><b>データの更新と検査</b></summary>

Python 3.10 以上で、リポジトリ直下から実行します。

```sh
python scripts/check_overview.py
python scripts/sync_collection.py
python scripts/check_datasheet_sources.py
python -m unittest discover -s scripts
```

マスターや出典から型番ページ、分類別 JSON、資料の収集状況を作り直す場合は `python scripts/sync_collection.py --apply` の後に検査を繰り返します。PDF を手元で照合する場合は `python scripts/check_datasheet_sources.py --cached`、取得を伴う場合は `--download` を使います。PDF は Git 管理外です。PyMuPDF があれば `--cached --check-pages` で登録ページが範囲内か確認できます。

隣に 7400SeriesCollection がある場合は次も実行します。2行目は非公開台帳がある場合のみ使用します。

```sh
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
python ../7400SeriesCollection/scripts/ledger_rarity.py .
```

作業の規則は [AGENTS.md](AGENTS.md)、経緯は[作業記録](work-in-progress/)にあります。

</details>

<details>
<summary><b>7400SeriesCollection との関係</b></summary>

GitHub と独立した作業コピーの名前は `K155SeriesCollection` です。台帳識別子 `K1`、`K1_` で始まるファイル名と旧管理番号は維持しています。7400SeriesCollection では `seriesK1/` から公開データを参照します。実品の台帳は独立した作業コピーにだけ置きます。

</details>

<details>
<summary><b>フォルダの構成</b></summary>

```text
K155SeriesCollection/
├── overview/                 # マスターと、分類ごとの一覧
├── datasheets/               # 出典の記録と収集状況（PDF 本体は Git 管理外）
├── usage/                    # 型番別ページ、互換ロジックの比較、資料照合の手順
├── structures/               # 【サブモジュール】回路構造の資料（K155SeriesStructure）
├── docs/                     # レア度の査定、概要の図、ロゴ
├── schemas/                  # レア度の列挙定義
├── scripts/                  # 検査、一覧の生成、出典の確認、テスト
├── getstarting.example/      # 台帳（入手履歴）の雛形。実データの getstarting/ は Git 管理外
├── work-in-progress/         # 作業ログと調査記録
└── AGENTS.md                 # 作業の規則（AI エージェント共通）
```

</details>

## ライセンス

リポジトリ本体は [MIT License](LICENSE)。`SOUL.md`（会話用のロールプレイプロンプト）は対象外で、条件は [ROLEPLAY-LICENSE.md](ROLEPLAY-LICENSE.md) にあります。概要の図の書体（マルミーニャ・でんきチップ・ヘッドアップデイジー）は SIL OFL 1.1 で、画像に描いただけです。フォントのファイルは含みません。

ラストラステクニカ・インストゥルメントのロゴ（[`docs/brand/`](docs/brand/README.md)）はこのリポジトリの MIT License の対象に含まず、[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja) で提供します。
