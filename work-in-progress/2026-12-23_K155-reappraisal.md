# 74系の共通手順による汎用番号の再査定

2026-12-23 JST。[初回査定](2026-12-23_K155-catalog.md)の85件を[共通手順](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/rarity-appraisal.md)で再確認した。対象は汎用番号。実型番の査定や購入計画、互換番号は変更していない。

## 判定と反映

- 既存の Rare 71件は維持。承認された К155（ЛЕ1・ЛЛ1・ЛН2・ЛН3・ЛП9）、К555（ИЕ6・ИР23・КП2・ЛА9・ЛЕ1・ЛИ1・ЛП5・ТВ9）の13件は独立した専門店の販売表示を確認し、未判定から暫定 Rare とした。К155ЛА9 は未判定のまま。
- 国内1件、日本向け46件、海外37件で Rare は84件。マスターの列挙値は共通のまま、[査定表](../docs/rarity.md)の経路から日本向け販売未確認の37件を一覧と型番ページで区別した。
- research 手順でメーカーの注文表と2026年版カタログを照合し、後継表記を含む9件の掲載を確認した。残る76件の現廃は不明。汎用番号全体の終了を確認できたものはなく、Abolition(R+) への変更は0件。

## 検証

```sh
python scripts/sync_collection.py --apply
python scripts/sync_collection.py
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
python scripts/check_datasheet_sources.py --cached --check-pages
python -m unittest discover -s scripts -q
python ../7400SeriesCollection/scripts/ledger_rarity.py .
git diff --check
```

元のマスターとの差は承認された13件の Rarity のみ。分類と85件の評価表示が一致し、再生成差分なし。74系の対応81組が一致。PDF 31件のハッシュ・頁と Web 54件の書式、単体テスト26件、台帳との整合を確認した。

## 残課題

- 海外37件の個人向け日本発送と最低注文条件、К155ЛА9 の刻印と販売対象を確認する。生産終了の通知が見つかった場合は他社や別外形の供給も再確認する。
- К155РУ2・К155ТМ7 は店によって外形の記載が異なる。メーカーの個別資料が確認できるまでピン数を確定しない。
