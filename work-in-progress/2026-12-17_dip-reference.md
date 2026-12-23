# 汎用 DIP の同機能品を探すための資料調査（2026-12-17）

公開カタログを機能別に広げ、番号から具体的な DIP 注文型番を引けるようにした。英語版 Wikipedia の一覧と関連項目は候補の検索に使用した。以下にはメーカー資料で機能と外形を照合できた品種を掲載する。各表は分野別の抜粋で、記事の全項目や同一仕様の代替品の一覧ではない。

[レア度判定表](../docs/rarity.md)の同じ汎用型番の行に、メーカーの状態と小口流通の根拠を記載した。PDF は [出典 JSON](../datasheets/various_dip_sources.json) の SHA-256 と組にして扱う。

## オペアンプ、コンパレーター、表示、タイマー

[LM 系列の一覧](https://en.wikipedia.org/wiki/List_of_LM-series_integrated_circuits)と[リニア IC 一覧](https://en.wikipedia.org/wiki/List_of_linear_integrated_circuits)から増幅器、比較器、表示ドライバーとタイマーを選定した。[555 の派生品](https://en.wikipedia.org/wiki/555_timer_IC)と [NE5532](https://en.wikipedia.org/wiki/NE5532) も参照し、TL07x と TLC 系は TI の同機能品から補った。

LM13700 の旧 DIP 実型番は [TI 終了通知 20210505000.3 の3頁](https://www.mouser.com/PCN/Texas_Instruments_PCN20210505000_2021051212340278.pdf#page=3) で確認した。LM3914 は [TI 終了通知 20171214001 の2頁](https://www.mouser.com/PCN/Texas_Instruments_PCN20171214001_20171219131857164.pdf#page=2) を旧注文表より優先した。

| 汎用型番 | 機能 | レア度 | 実型番と外形 | 資料番号と版 | PDF 頁 | 参照日 |
|---|---|---|---|---|---|---|
| [LM311](../usage/parts/LM311/LM311.md) | ストローブ付き差動コンパレーター | Commons | TI LM311P · DIP-8 | SLCS007K · Rev. K, 2017-03 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm311.pdf#page=1)、[25](https://www.ti.com/lit/ds/symlink/lm311.pdf#page=25) | 2026-12-17 |
| [LM393](../usage/parts/LM393/LM393.md) | 2回路差動コンパレーター | Commons | TI LM393P · DIP-8 | SLCS005AH · Rev. AH, 2025-04 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm393.pdf#page=1)、[27](https://www.ti.com/lit/ds/symlink/lm393.pdf#page=27) | 2026-12-17 |
| [LM2903](../usage/parts/LM2903/LM2903.md) | 2回路差動コンパレーター | Commons | TI LM2903P · DIP-8 | SLCS005AH · Rev. AH, 2025-04 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm2903.pdf#page=1)、[24](https://www.ti.com/lit/ds/symlink/lm2903.pdf#page=24) | 2026-12-17 |
| [LM2901](../usage/parts/LM2901/LM2901.md) | 4回路差動コンパレーター | Normal | TI LM2901N · DIP-14 | SLCS006Z · Rev. Z, 2025-05 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm2901.pdf#page=1)、[28](https://www.ti.com/lit/ds/symlink/lm2901.pdf#page=28) | 2026-12-17 |
| [LM2904](../usage/parts/LM2904/LM2904.md) | 2回路オペアンプ | Normal | TI LM2904P · DIP-8 | SLOS068AB · Rev. AB, 2024-10 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm2904.pdf#page=1)、[36](https://www.ti.com/lit/ds/symlink/lm2904.pdf#page=36) | 2026-12-17 |
| [LM741](../usage/parts/LM741/LM741.md) | 汎用オペアンプ | Commons | TI LM741CN/NOPB · DIP-8 | SNOSC25D · Rev. D, 2015-10 / Package Option Addendum 2025-11-10 | [1](https://www.ti.com/lit/ds/symlink/lm741.pdf#page=1)、[13](https://www.ti.com/lit/ds/symlink/lm741.pdf#page=13) | 2026-12-17 |
| [LM348](../usage/parts/LM348/LM348.md) | 4回路オペアンプ | Normal | TI LM348N · DIP-14 | SLOS058D · Rev. D, 2026-12 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm348.pdf#page=1)、[11](https://www.ti.com/lit/ds/symlink/lm348.pdf#page=11) | 2026-12-17 |
| [LM386](../usage/parts/LM386/LM386.md) | 低電圧オーディオパワーアンプ | Commons | TI LM386N-1/NOPB · DIP-8 | SNAS545D · Rev. D, 2023-08 / Package Option Addendum 2025-11-09 | [1](https://www.ti.com/lit/ds/symlink/lm386.pdf#page=1)、[22](https://www.ti.com/lit/ds/symlink/lm386.pdf#page=22) | 2026-12-17 |
| [LM318](../usage/parts/LM318/LM318.md) | 高速オペアンプ | Normal | TI LM318P · DIP-8 | SLOS063B · Rev. B, 2002-12 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm318.pdf#page=1)、[5](https://www.ti.com/lit/ds/symlink/lm318.pdf#page=5) | 2026-12-17 |
| [NE5532](../usage/parts/NE5532/NE5532.md) | 低雑音オーディオ用2回路オペアンプ | Commons | TI NE5532P · DIP-8 | SLOS075K · Rev. K, 2025-12 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/ne5532.pdf#page=1)、[13](https://www.ti.com/lit/ds/symlink/ne5532.pdf#page=13) | 2026-12-17 |
| [TL071](../usage/parts/TL071/TL071.md) | 低雑音FET入力オペアンプ | Normal | TI TL071CP · DIP-8 | SLOS080W · Rev. W, 2025-07 / Package Option Addendum 2026-12-12 | [1](https://www.ti.com/lit/ds/symlink/tl071.pdf#page=1)、[36](https://www.ti.com/lit/ds/symlink/tl071.pdf#page=36) | 2026-12-17 |
| [TL072](../usage/parts/TL072/TL072.md) | 低雑音FET入力2回路オペアンプ | Normal+ | TI TL072CP · DIP-8 | SLOS080W · Rev. W, 2025-07 / Package Option Addendum 2026-12-12 | [1](https://www.ti.com/lit/ds/symlink/tl072.pdf#page=1)、[38](https://www.ti.com/lit/ds/symlink/tl072.pdf#page=38) | 2026-12-17 |
| [LM13700](../usage/parts/LM13700/LM13700.md) | バッファー付き2回路トランスコンダクタンスアンプ | Abolition(R+) | TI LM13700N/NOPB · DIP-16 | SNOSBW2F · Rev. F, 2015-11 | [1](https://www.ti.com/lit/ds/symlink/lm13700.pdf#page=1) | 2026-12-17 |
| [LM3914](../usage/parts/LM3914/LM3914.md) | 10段ドット／バー表示LEDドライバー | Abolition(R+) | TI LM3914N-1/NOPB · DIP-18 | SNVS761B · Rev. B, 2013-03 / Package Option Addendum 2017-08-23 | [1](https://www.ic-components.cz/files/80/LM3914N-1-NOPB.pdf#page=1)、[25](https://www.ic-components.cz/files/80/LM3914N-1-NOPB.pdf#page=25) | 2026-12-17 |
| [NE556](../usage/parts/NE556/NE556.md) | 2回路バイポーラタイマー | Commons | TI NE556N · DIP-14 | SLFS023I · Rev. I, 2025-03 / Package Option Addendum 2026-09-18 | [1](https://www.ti.com/lit/ds/symlink/ne556.pdf#page=1)、[15](https://www.ti.com/lit/ds/symlink/ne556.pdf#page=15) | 2026-12-17 |
| [TLC555](../usage/parts/TLC555/TLC555.md) | 単回路CMOSタイマー | Commons | TI TLC555CP · DIP-8 | SLFS043K · Rev. K, 2026-01 / Package Option Addendum 2026-09-18 | [1](https://www.ti.com/lit/ds/symlink/tlc555.pdf#page=1)、[29](https://www.ti.com/lit/ds/symlink/tlc555.pdf#page=29) | 2026-12-17 |
| [TLC556](../usage/parts/TLC556/TLC556.md) | 2回路CMOSタイマー | Normal | TI TLC556CN · DIP-14 | SLFS047D · Rev. D, 2026-03 / Package Option Addendum 2026-12-09 | [1](https://www.ti.com/lit/ds/symlink/tlc556.pdf#page=1)、[22](https://www.ti.com/lit/ds/symlink/tlc556.pdf#page=22) | 2026-12-17 |
| [LM555](../usage/parts/LM555/LM555.md) | 単回路タイマー | Commons | TI LM555CN/NOPB · DIP-8 | SNAS548D · Rev. D, 2015-01 / Package Option Addendum 2025-11-10 | [1](https://www.ti.com/lit/ds/symlink/lm555.pdf#page=1)、[17](https://www.ti.com/lit/ds/symlink/lm555.pdf#page=17) | 2026-12-17 |

## 回線インターフェース、光結合、ダーリントンアレイ

[MAX232](https://en.wikipedia.org/wiki/MAX232) と [ULN2003A](https://en.wikipedia.org/wiki/ULN2003A) から送受信器と負荷駆動用アレイを調べた。SN75188 と ULN2002A は TI の共通資料、4N36 と 4N37 は Vishay の 4N35 と共通の注文表から補った。MC1488N と SN75188N は同一資料に現行品と終了品が併記されている。

| 汎用型番 | 機能 | レア度 | 実型番と外形 | 資料番号と版 | PDF 頁 | 参照日 |
|---|---|---|---|---|---|---|
| [MAX232](../usage/parts/MAX232/MAX232.md) | チャージポンプ内蔵RS-232送受信器（送信2・受信2） | Normal | TI MAX232N · DIP-16 | SLLS047N · Rev. N, 2024-02 / Package Option Addendum 2026-03-10 | [1](https://www.ti.com/lit/ds/symlink/max232.pdf#page=1)、[13](https://www.ti.com/lit/ds/symlink/max232.pdf#page=13) | 2026-12-17 |
| [MC1488](../usage/parts/MC1488/MC1488.md) | 4回路RS-232ラインドライバー | Abolition(R+) | TI MC1488N · DIP-14 | SLLS094C · Rev. C, 2004-05 / Package Option Addendum 2026-11-20 | [1](https://www.ti.com/lit/ds/symlink/mc1488.pdf#page=1)、[8](https://www.ti.com/lit/ds/symlink/mc1488.pdf#page=8) | 2026-12-17 |
| [MC1489](../usage/parts/MC1489/MC1489.md) | 4回路RS-232ラインレシーバー | Abolition(R+) | TI MC1489N · DIP-14 | SLLS095D · Rev. D, 1998-10 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/mc1489.pdf#page=1)、[10](https://www.ti.com/lit/ds/symlink/mc1489.pdf#page=10) | 2026-12-17 |
| [SN75188](../usage/parts/SN75188/SN75188.md) | 4回路RS-232ラインドライバー | Normal+ | TI SN75188N · DIP-14 | SLLS094C · Rev. C, 2004-05 / Package Option Addendum 2026-11-20 | [1](https://www.ti.com/lit/ds/symlink/sn75188.pdf#page=1)、[8](https://www.ti.com/lit/ds/symlink/sn75188.pdf#page=8) | 2026-12-17 |
| [4N36](../usage/parts/4N36/4N36.md) | ベース端子付きフォトトランジスター出力フォトカプラー | Normal | Vishay 4N36 · DIP-6 | 81181 · Rev. 1.2, 2010-01-07 | [1](https://www.vishay.com/docs/81181/4n35.pdf#page=1)（印刷 153） | 2026-12-17 |
| [4N37](../usage/parts/4N37/4N37.md) | ベース端子付きフォトトランジスター出力フォトカプラー | Normal | Vishay 4N37 · DIP-6 | 81181 · Rev. 1.2, 2010-01-07 | [1](https://www.vishay.com/docs/81181/4n35.pdf#page=1)（印刷 153） | 2026-12-17 |
| [ULN2002A](../usage/parts/ULN2002A/ULN2002A.md) | PMOS駆動用7回路ダーリントントランジスターアレイ | Normal | TI ULN2002AN · DIP-16 | SLRS027T · Rev. T, 2025-03 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/uln2002a.pdf#page=1)、[23](https://www.ti.com/lit/ds/symlink/uln2002a.pdf#page=23) | 2026-12-17 |
| [ULN2003A](../usage/parts/ULN2003A/ULN2003A.md) | クランプダイオード付き7回路ダーリントントランジスターアレイ | Commons | TI ULN2003AN · DIP-16 | SLRS027T · Rev. T, 2025-03 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/uln2003a.pdf#page=1)、[23](https://www.ti.com/lit/ds/symlink/uln2003a.pdf#page=23) | 2026-12-17 |
| [ULN2803A](../usage/parts/ULN2803A/ULN2803A.md) | クランプダイオード付き8回路ダーリントントランジスターアレイ | Commons | STMicroelectronics ULN2803A · DIP-18 | DocID1536 · Rev. 4, 2018-06 | [1](https://www.st.com/resource/en/datasheet/uln2803a.pdf#page=1) | 2026-12-17 |

## SRAM と EPROM

[EPROM の型番表](https://en.wikipedia.org/wiki/EPROM)から容量別に選定した。表の番号と、ここで確認したプラスチック DIP の OTP 品とを区別した。27C010～27C080 の該当4品は [Microchip CAAN-08FCZP770（2026-04-10、1頁）](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/8915/CAAN-08FCZP770.pdf#page=1) の対象。27C256 はこの通知の対象に含めていない。SRAM はメーカーの 6116 資料で 2K語 × 8ビット品を補った。

| 汎用型番 | 機能 | レア度 | 実型番と外形 | 資料番号と版 | PDF 頁 | 参照日 |
|---|---|---|---|---|---|---|
| [6116](../usage/parts/6116/6116.md) | 2K語 × 8ビットの非同期SRAM | Rare | Renesas 6116SA15TPG · DIP-24 | 6116SA/6116LA · 2020-07-17 | [1](https://www.renesas.com/en/document/dst/6116sala-data-sheet?r=13278#page=1)、[11](https://www.renesas.com/en/document/dst/6116sala-data-sheet?r=13278#page=11) | 2026-12-17 |
| [27C256](../usage/parts/27C256/27C256.md) | 32K語 × 8ビットのOTP EPROM | Normal | Microchip AT27C256R-45PU · DIP-28 | DS20006674A · Rev. A, 2022 | [1](https://ww1.microchip.com/downloads/aemDocuments/documents/MPD/ProductDocuments/DataSheets/AT27C256R-256-Kbit-%2832Kx8%29-One-Time-Programmable-Read-Only-Memory-20006674A.pdf#page=1)、[20](https://ww1.microchip.com/downloads/aemDocuments/documents/MPD/ProductDocuments/DataSheets/AT27C256R-256-Kbit-%2832Kx8%29-One-Time-Programmable-Read-Only-Memory-20006674A.pdf#page=20) | 2026-12-17 |
| [27C010](../usage/parts/27C010/27C010.md) | 128K語 × 8ビットのOTP EPROM | Abolition(R+) | Atmel AT27C010-70PU · DIP-32 | 0321N · Rev. N, 2011-04 | [1](https://ww1.microchip.com/downloads/cn/DeviceDoc/cn594791.pdf#page=1)、[9](https://ww1.microchip.com/downloads/cn/DeviceDoc/cn594791.pdf#page=9) | 2026-12-17 |
| [27C020](../usage/parts/27C020/27C020.md) | 256K語 × 8ビットのOTP EPROM | Abolition(R+) | Atmel AT27C020-90PU · DIP-32 | 0570H · Rev. H, 2011-04 | [1](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0570.pdf#page=1)、[10](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0570.pdf#page=10) | 2026-12-17 |
| [27C040](../usage/parts/27C040/27C040.md) | 512K語 × 8ビットのOTP EPROM | Abolition(R+) | Atmel AT27C040-70PU · DIP-32 | 0189J · Rev. J, 2012-10 | [1](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0189.pdf#page=1)、[9](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0189.pdf#page=9) | 2026-12-17 |
| [27C080](../usage/parts/27C080/27C080.md) | 1M語 × 8ビットのOTP EPROM | Abolition(R+) | Atmel AT27C080-90PU · DIP-32 | 0360N · Rev. N, 2015-04 | [1](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0360.pdf#page=1)、[9](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0360.pdf#page=9) | 2026-12-17 |

## Z80 周辺回路

[Zilog Z80 の周辺回路](https://en.wikipedia.org/wiki/Zilog_Z80)を起点に、Zilog 1992 年版の機能記述と巻末注文表を照合した。SIO/1 の照合を完了し、同系列の PIO と CTC を追加した。

CTC の注文表（印刷1311頁）には DIP が40ピンと記載されるが、機能説明と図2a（印刷83頁）は28ピンで、[Z84C3006PEC の販売店仕様](https://www.digikey.com/en/products/detail/zilog/Z84C3006PEC/305474)とも一致する。[ZAC25-0031（2025-02-27、1頁）](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6596/PCN_ZAC25-0031.pdf#page=1) は Z84C30 の終了と残存在庫を案内しており、在庫表の PEG と旧資料の PEC を区別した。

| 汎用型番 | 機能 | レア度 | 実型番と外形 | 資料番号と版 | PDF 頁 | 参照日 |
|---|---|---|---|---|---|---|
| [Z8441](../usage/parts/Z8441/Z8441.md) | Z80用2チャネルシリアルI/O（SIO/1） | Rare | Zilog Z0844104PSC · DIP-40 | Microprocessors and Peripherals · Volume I Databook, 1992 | [102](https://bitsavers.trailing-edge.com/components/zilog/_dataBooks/1992_Zilog_Microprocessors_and_Peripherals.pdf#page=102)（印刷 99）、[103](https://bitsavers.trailing-edge.com/components/zilog/_dataBooks/1992_Zilog_Microprocessors_and_Peripherals.pdf#page=103)（印刷 100）、[1314](https://bitsavers.trailing-edge.com/components/zilog/_dataBooks/1992_Zilog_Microprocessors_and_Peripherals.pdf#page=1314)（印刷 1311） | 2026-12-17 |
| [Z84C20](../usage/parts/Z84C20/Z84C20.md) | Z80用2ポートパラレルI/O（PIO） | Rare | Zilog Z84C2006PEC · DIP-40 | Microprocessors and Peripherals · Volume I Databook, 1992 | [70](https://bitsavers.trailing-edge.com/components/zilog/_dataBooks/1992_Zilog_Microprocessors_and_Peripherals.pdf#page=70)（印刷 67）、[1314](https://bitsavers.trailing-edge.com/components/zilog/_dataBooks/1992_Zilog_Microprocessors_and_Peripherals.pdf#page=1314)（印刷 1311） | 2026-12-17 |
| [Z84C30](../usage/parts/Z84C30/Z84C30.md) | Z80用4チャネルカウンター／タイマー（CTC） | Abolition(R+) | Zilog Z84C3006PEC · DIP-28 | Microprocessors and Peripherals · Volume I Databook, 1992 | [86](https://bitsavers.trailing-edge.com/components/zilog/_dataBooks/1992_Zilog_Microprocessors_and_Peripherals.pdf#page=86)（印刷 83）、[1314](https://bitsavers.trailing-edge.com/components/zilog/_dataBooks/1992_Zilog_Microprocessors_and_Peripherals.pdf#page=1314)（印刷 1311） | 2026-12-17 |

## 未入手候補の参照

`python scripts/list_candidates.py` で公開マスターと手元の入手履歴を汎用型番で照合する。履歴にある型番は受領のみの場合も除外し、未照合・未判定の型番を候補に含めない。履歴が存在しない場合は全件を未入手とみなさず終了する。結果は画面にだけ表示する。

## 検証

- メーカー資料の機能、注文型番、外形を目視照合した。資料の読解には kicad-happy のデータシート照合手順を使い、公開範囲と未照合表示は code-review の手順で点検した。
- `python scripts/sync_collection.py --apply` で分類別 JSON、資料目次と型番ページを更新した。
- `python scripts/check_overview.py` と `python scripts/sync_collection.py` でマスターの形式と再生成結果が一致した。
- `python scripts/check_datasheet_sources.py --cached --check-pages` で資料の SHA-256 と参照ページ範囲を確認した。
- `python -m unittest discover -s scripts` と `git diff --check` が合格した。
- `python scripts/list_candidates.py` の出力に入手履歴と同じ型番や重複がないこと、台帳がない環境で候補を出力しないことを確認した。
- 追加35型番の内訳は Commons 11、Normal 11、Normal+ 2、Rare 2、Abolition(R+) 9。既存の Z8441 は別に Rare と判定した。公開マスターは計59型番、資料照合済み50型番、査定済み52型番。出典51件の検査と20件の試験に合格した。

## 残課題

未照合の品種は資料と入手経路が確認できた段階で再判定する。販売店の即納可否は変動する。電気的な置換と実機動作は未検証。
