# 汎用 DIP の読み方を示す図

[README](../../../README.md) の図は、いずれも資料を探すための模式図です。ピン配置や実装寸法を決めるときは、型番ページからメーカー資料を開いてください。

| 図 | 表示用 PNG | 編集元（キャンバスのアートボード） | 出典 |
|---|---|---|---|
| 刻印からメーカー資料を引く | [collection_features.png](collection_features.png) | `DipFeatures.dc.html` | [NE555](../../../usage/parts/NE555/NE555.md) |
| 同じ 28 ピンでも、端子列の間隔が違う | [6264_pitch.png](6264_pitch.png) | `DipPitch6264.dc.html` | [6264](../../../usage/parts/6264/6264.md) |

## 刻印からメーカー資料を引く

STMicroelectronics の NE555N を例に、刻印の実型番を末尾の N まで控え、汎用型番 NE555 の型番ページから注文表に進む 3 つの手順を示します。Doc ID 2182 Rev. 6 の PDF 18 頁で、N が DIP-8 であることを確認しました。金の線は調べる順番です。末尾の記号の意味はメーカーごとに違うため、他社品はその会社の注文表で確かめてください。

## 同じ 28 ピンでも、端子列の間隔が違う

日立 ADE-203-454B (Z) Rev. 2.0 の PDF 2 頁で注文型番、13・14 頁で外形を確認しました。金の寸法線は向かい合う 2 列の端子の中心間隔です。HM6264BLP-8L（DP-28）は 600 mil（15.24 mm）、HM6264BLSP-8L（DP-28N）は 300 mil（7.62 mm）で、端子ピッチ 2.54 mm と片側 14 本は共通です。2 つは同じ縮尺で描いていますが、実寸印刷用の図面ではありません。

## 制作と差し替え

- 編集元は Claude Design のキャンバス「VariousDIPSeriesCollection README 図解」（頁「VariousDIPSeriesCollection：README」）。アートボードは生成スクリプト `project/work/make.py` で作り、PNG は幅 1128 px を 2 倍の解像度で書き出して 64 色に減色しています。
- 見た目は 7400SeriesCollection・4000SeriesCollection の図と同じ基板風です（基板の緑、白いシルク、金の線、水色の補足）。本文はマルミーニャ（x12y12pxMaruMinya）、型番・パッケージ名はでんきチップ（x8y12pxDenkiChip）、寸法の値はヘッドアップデイジー（x14y24pxHeadUpDaisy）で、いずれも作者は患者長ひっく。フォント本体はリポジトリに含めず、画像に描くだけです。
- 初版（2026-12-17）は下書き SVG と PNG でした。清書（2026-12-18）で PNG を同じファイル名のまま差し替え、下書き SVG は削除しました。経緯は [作業記録](../../../work-in-progress/2026-12-18_figures-clean.md) にあります。
- 図を直すときは、図と README の代替テキストの型番・単位・参照ページを照合してください。
