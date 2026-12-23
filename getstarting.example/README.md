# K1 系の入手履歴 v2

[架空の記入例](K1_series_ic_collection_acquisition_history.example.json)を参照し、新規時だけ `getstarting/K1_series_ic_collection_acquisition_history.json` を空配列で作ります。既存ファイルは上書きしません。購入計画・希望の雛形も空配列で、実際の記入は所有者が行います。

1. [マスター](../overview/K1_series_ic_overview.json)と同じ順で、キリル文字の `PartNumber` ごとに1行を作ります。`LedgerVersion` は 2、`Rarity` と任意の `isDIP` は K1 マスターに合わせます。
2. `GottenItemsMN_CMOS`・`GottenItemsMN_TTL`・`GottenItemsMN_Other` のいずれか一つに実型番を置きます。従来の「ラテン転写/原綴り」は1件です。系列未確認は Other とし、接尾辞を残します。74 系や別名の行には加算しません。
3. `GottenItemsMaker` には刻印で確認したメーカーを記入します。`GottenItemsCheck` は実型番ごと、`SubRarity` はその中でメーカーごとに記録します。記録なしは表示用に `(未特定)` を使い、査定を null に保ちます。
4. 写真で特定した入手分は `photo`、本人照合は `owner`、受領のみは `received` です。写真の個数は `PhotoCount`、重複しない本人照合分は `OwnerCount` に記録します。旧台帳で個数不明のときは補いません。未着の注文は分けます。
5. `FakeCaution` は注意あり true、注意不要 false、未判定 null。`isConfirmated` は写真または本人照合済みで注意不要の入手分のみ true、ほかの入手分は null です。行の注意は1件でも true なら true、すべて false なら false、残りは null。行の確認は全件 true のときだけ true です。

## 更新前後の検査

[共通の保存ルール](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/ledger-storage.md)に従い、更新前に `getstarting/.temp/` に退避します。照合資料は `photo-check/`、実型番別の査定根拠は `rarity-evidence/subrarity.json`、非公開の記録は `.wip/` に置きます。すべて `getstarting/` の内側です。

```sh
python ../7400SeriesCollection/scripts/ledger_rarity.py .
python ../7400SeriesCollection/scripts/ledger_rarity.py . --apply
python ../7400SeriesCollection/scripts/ledger_rarity.py .
python -m unittest discover -s scripts -p test_k1.py
```

最初の検査で差分の理由を確かめてから更新します。更新後は差分がなく、`getstarting/rarity.html` で両表記から検索できることを確認します。7400 専用の注文履歴更新コマンドは使いません。
