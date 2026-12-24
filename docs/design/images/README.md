# 概要の図

[README](../../../README.md) の図は、資料を探すための模式図です。ピン配置や定格を決めるときは、型番ページから資料を開いてください。

- 正本ではありません。内容の正本は下の表の「対応する箇所」です。食い違ったら正本を正とし、図を直します。
- 件数は図に入れていません。増えるたびに図が古くなるためです。

| ファイル | アートボード | 内容 | 対応する箇所 |
|---|---|---|---|
| [collection_features.png](collection_features.png) | `K155Features` | キリル型番ひとつから、`overview/`・`usage/checklist.md`・`docs/rarity.md`・`datasheets/`・`usage/parts/`・`structures/` へ同じ番号でたどれる | `README.md`「どこから調べるか」、`AGENTS.md` |
| [part_number.png](part_number.png) | `K155Number` | К155ЛА3 を先頭の文字・シリーズ・機能・番号に分けて読む。キリル表記・ラテン表記・74 系の番号の対応 4 例 | [型番一覧](../../../usage/index.md)、[互換ロジックの比較](../../../usage/checklist.md) |

書き出し: 2026-12-24。

## 制作と差し替え

- 編集元は Claude Design のキャンバス「K155SeriesCollection README 図解」（https://claude.ai/artifact/PvoG8hdnUjDarFosZQNKTr）です。図を直すときは、アートボードを直してから書き出し直します。PNG を画像編集で直しません。
- PNG は幅 1128 px を 2 倍の解像度で書き出し、64 色に減色しています。
- 見た目は 7400SeriesCollection・4000SeriesCollection の図と同じ基板風です（基板の緑、白いシルク、金の線、水色の補足）。太い枠は入口になるデータと別リポジトリの回路、破線の枠は Git 管理外です。
- 書体は患者長ひっく（hicc）さんのドット文字で、本文がマルミーニャ（x12y12pxMaruMinya）、ラテン文字の型番・ファイル名がでんきチップ（x8y12pxDenkiChip）、大きい型番がヘッドアップデイジー（x14y24pxHeadUpDaisy）です。でんきチップにはキリル文字がないので、キリル文字の型番は小さい字をマルミーニャ、大きい字をヘッドアップデイジーで描きます。どれも SIL OFL 1.1 で、フォント本体はリポジトリに含めず、画像に描くだけです。
- 図を直すときは、README の代替テキストの型番と、図の中の対応番号をマスターと照合してください。
