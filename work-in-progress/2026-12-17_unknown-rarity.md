# 機能不明時のレア度表示

## 目的と変更

機能の裏付けが取れない場合と、入手性をまだ調査していない場合を区別する。[判定基準](../docs/rarity.md)で前者を JSON の `null`、後者を空文字と定義した。10区分と購入計画の対応は維持した。

- `scripts/check_overview.py` は未照合時に明示した `null` を受け付ける。キーの欠落、表示名の直書き、照合済み品の `null` はエラーとする。
- `scripts/sync_collection.py` は分類 JSON に元の値を残し、一覧と型番ページで `Unknown(-)` または「未判定」と表示する。
- [記入方法](../getstarting.example/README.md)に非 DIP の判定範囲を記した。個体別の代替判定からマスターの `isDIP` を変更しない。

## 検証

追加試験は実装前に値の検査と表示でそれぞれ失敗し、対応後に成功した。マスター24件のうち照合済み14件、評価済み16件。再生成後の差分検査で不一致なし。キャッシュ済み出典15件のページ検査にエラーなし。単体試験19件成功。

```sh
python scripts/check_overview.py
python scripts/sync_collection.py --apply
python scripts/sync_collection.py
python scripts/check_datasheet_sources.py --cached --check-pages
python -m unittest discover -s scripts
git diff --check
```

## 残課題

機能不明の型番は製造元の資料で用途を確認してから小口入手性を再査定する。検査スクリプトは資料に基づく機能判定の妥当性までは評価しない。
