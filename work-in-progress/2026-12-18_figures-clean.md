# README の図解の清書　2026-12-18

[2026-12-17 の下書き](2026-12-17_figures.md)の残課題「Claude Design の清書と差し替え後の表示確認」に対応した。

## 目的

README の図 2 枚（`collection_features.png`・`6264_pitch.png`）を、7400 系・4000 系と同じ基板風の見た目と書体で清書する。

## 変更点

- Claude Design のキャンバス「VariousDIPSeriesCollection README 図解」を新しく作り、アートボード `DipFeatures.dc.html`・`DipPitch6264.dc.html` を置いた。4000 系のキャンバスとは分けた。
- 図 1 は、刻印 → 汎用型番 → 注文表の 3 手順を番号付きの欄に分け、金の線と矢印で順番を示した。IC の刻印と手順の末尾記号 N を金色で対応させ、DIP-8 の端子番号（1 番は左下）を入れた。
- 図 2 は、2 つの外形を同じ縮尺（端子ピッチ 2.54 mm = 27 px）で並べ、寸法線を向かい合う端子列の中心に合わせた。端子番号 1・14・15・28 と、共通の端子ピッチの目盛りを加えた。本体の幅の比率は下書きのまま。
- 書体は本文がマルミーニャ、型番がでんきチップ、寸法の値がヘッドアップデイジー（7400 系の決まりと同じ）。
- PNG は同じファイル名で差し替え、下書き SVG 2 点を削除した。`docs/design/images/README.md` に図の一覧・キャンバス名・アートボード名を書いた。

## 検証

- 図中の型番・資料番号・頁・寸法は、README の代替テキスト、`docs/design/images/README.md`、下書き SVG と照合して一致（資料の再読はしていない。照合は 2026-12-17 の記録による）。
- PNG はヘッドレス Chromium で幅 1128 px・2 倍に描画し、目視で文字のはみ出し・重なりがないことを確認。キャンバス上の表示も確認した。
- `python -m unittest discover -s scripts`（20 件）が合格。`python scripts/sync_collection.py` と `python scripts/check_overview.py` もエラーなし（Python 3.14.0）。

## 残課題

- GitHub 上での README の表示確認（push 後）。
