# K1 と 74 系の互換ロジック

[型番一覧](index.md) · [資料の登録先](../datasheets/K1_sources.json) · [74 系の照合記録](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/work-in-progress/2026-12-08_compatible_part_numbers.md)

対応は機能ごとの検索に使います。配線の流用には実型番ごとの確認が必要です。「手元」は二つの作業コピーを同じ階層に置いた場合のリンクです。

### 74x50

[К1ЛР551 / K1LR551](parts/К1ЛР551/К1ЛР551.md) ↔ [74x50 の動作例（手元）](../../7400SeriesCollection/usage/02_nand_and_gates/74x50/74x50.md) · [GitHub](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x50/74x50.md)

[装置技術資料](https://djvu.online/file/SK39KkKa4AD9W)の印刷29頁、表8にある旧表記と後継表記の対応をたどります。参考 PDF は後継表記の К155ЛР1 用です。旧刻印の部品と後継品を別々に数える根拠にはなりません。

### 74x53

[К131ЛР3 / K131LR3](parts/К131ЛР3/К131ЛР3.md) ↔ [74x53 の動作例（手元）](../../7400SeriesCollection/usage/02_nand_and_gates/74x53/74x53.md) · [GitHub](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x53/74x53.md)

対応候補は **74H53** です。リンク先の動作例は標準の SN7453N を扱います。入力構成の違いは上記の照合記録を参照してください。

### 74x141

[К155ИД1 / K155ID1](parts/К155ИД1/К155ИД1.md) ↔ [74x141 の動作例（手元）](../../7400SeriesCollection/usage/06_encoders_decoders/74x141/74x141.md) · [GitHub](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/06_encoders_decoders/74x141/74x141.md)

リンク先の動作例は SN74141N、ファクトチェック欄は К155ИД1 を扱います。BCD 入力の範囲外の挙動や出力の定格は、使用する製品の資料で確認してください。

## 資料照合

1. 刻印、製造元、改訂、外形を確認します。ラテン転写や後継表記を根拠にメーカーを補いません。
2. メーカー資料の注文表・外形図・端子図・機能表で対象品を確認します。推奨動作条件と絶対最大定格は別々に照合します。
3. 出典に資料番号、版、URL、参照日、SHA-256、読み取り箇所と信頼度を残します。データブックは印刷頁と PDF 頁を併記します。画像を目視し、信頼度 85% 未満の値は所有者の確認まで保留します。
4. 参考資料の登録、メーカー資料による確認、通電試験の結果を区別します。PDF の本文や画像は Git に含めません。
