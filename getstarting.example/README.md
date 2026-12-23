# 各種 DIP IC の入手履歴

[記入例](various_dip_series_ic_collection_acquisition_history.example.json)の構造で、Git 管理外の `getstarting/various_dip_series_ic_collection_acquisition_history.json` に記録する。新規作成時は空配列から始める。記入例の品種は転記しない。

- [公開マスター](../overview/various_dip_series_ic_overview.json)の順に、入手した汎用型番ごとに1行を置き、`isDIP` を合わせる。購入先不明は空配列にする。
- `GottenItemsMN_Other` に外形・速度などの記号を含む実型番を重複なく並べる。`GottenItemsMaker` は刻印で読めた表示名だけを実型番ごとに記入する。資料発行元と販売店から補わない。
- `GottenItemsCheck` に実型番ごとの判定を置く。`ItemState` は写真による照合が `photo`、本人照合が `owner`、受領のみが `received`。未受領の注文は入手分に含めない。
- `photo` では写真で同定した個数を `PhotoCount` に記入する。本人だけが同定した個体は `OwnerCount` に分ける。両方あれば `photo` とし、重複しない個数を正の整数で記録する。`owner` の個数は任意。`received` に照合個数は記入しない。写真番号・位置・保留分を非公開の照合表に残す。撮影し直した個体を以前の数に足さない。
- `FakeCaution` は注意ありなら true、注意不要なら false、未判定は null。`isConfirmated` は photo または owner で注意不要のときだけ true、それ以外の入手分は null。
- 行の注意は1件でも true なら true、全件 false なら false、ほかは null。確認済みは全件 true のときだけ true。空の入手行は作らない。

## DIP 以外の写真別明細

非公開の写真別明細に個体 ID、刻印、実際の外形、[レア度](../docs/rarity.md)、照合した資料と判定理由を記録する。機能を裏付けられない場合は JSON の `Rarity` を `null`、表の表示を `Unknown(-)` とする。非 DIP の個体は DIP 入手数に加えない。

写真別明細の `isNotDIP` は同じ系列・同じ機能の単体 DIP 品で代替できるかを記録する。公開マスターの `isDIP` は汎用型番での外形の有無を示すため、両者を機械的に反転しない。

| `isNotDIP` | 判定 |
|---|---|
| `true` | 対応する DIP 品を確認。候補の型番を併記する。 |
| `false` | 照合した製品の外形一覧で DIP 代替不可。対象系列と資料の範囲を残す。 |
| `null` | 資料不足で代替可否が未確定。 |

外形が違うため、代替候補を使うときは配線と電気的条件を別途確認する。変換基板や複数個による機能の再現は含めない。

## 更新前後の確認

更新を依頼されたときは元の台帳を同じ非公開フォルダ内に退避する。変更後はリポジトリのルートで `python -m unittest discover -s scripts -p test_various_dip.py -v` を実行する。手元に台帳がなければ実データの検査だけをスキップする。写真・個別明細・照合表はすべて `getstarting/` 内にとどめる。

## 購入計画・希望

`*_purchase_plan_*.example.json`（3区分）と `*_purchase_wishlist_*.example.json`（2区分）は空オブジェクト `{}` の初期ファイルです。入手履歴の配列とは別で、記入例の個体を購入予定にコピーしません。

## 配置の雛形

必要な雛形だけを `getstarting/` にコピーし、ファイル名から `.example` を外します。既存ファイルは上書きせず、実データは入れません。サブフォルダと真贋記録の置き場所は[共通の保存ルール](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/ledger-storage.md)に従います。
