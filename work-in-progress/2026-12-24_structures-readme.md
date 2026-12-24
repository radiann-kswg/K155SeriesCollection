# 回路構造資料の導入と README の整備　2026-12-24

## 目的

- 回路の内部構造をまとめた K155SeriesStructure を `structures/` のサブモジュールとして導入する（2026-12-24 所有者の指示）。
- README と図を、7400SeriesCollection・4000SeriesCollection と同じ構成にそろえる（同日、所有者の依頼）。

## 変更点

- `structures/` に K155SeriesStructure（`41d3877`）を追加し、`AGENTS.md` に参照の決まりを書いた。
- README を「どこから調べるか」「収録状況」「型番の読み方」「まず試す」「詳しく」の順に組み直した。登録と検査の説明は文を変えずに折りたたみへ移した。
- 図 2 枚（`collection_features.png`・`part_number.png`）を Claude Design のキャンバス「K155SeriesCollection README 図解」で作った。一覧と約束は [docs/design/images/README.md](../docs/design/images/README.md)。

## 実行コマンド

```sh
git submodule add https://github.com/radiann-kswg/K155SeriesStructure.git structures
python scripts/check_overview.py
python scripts/sync_collection.py
python scripts/check_datasheet_sources.py
python -m unittest discover -s scripts
```

## 検証結果

- 上の検査はすべてエラーなし（85 件、照合済み 0 件。テスト 26 件が成功）。README の相対リンクはすべて実在した。
- 図は PNG とキャンバスの表示を目視し、はみ出しと重なりがないことを確かめた。図の中の型番と 74 系の番号は、マスターと README の表に合わせた。

## 残課題

- 型番ページ（`usage/parts/`）から `structures/parts/` への直接のリンクは無い。`scripts/sync_collection.py` で生成する形を検討する。
- К555 の回路図は出典が見つかっておらず、Structure 側で未作成。
- GitHub 上での README の表示確認。
