# K1 系のレア度

[共通の査定手順](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/rarity-appraisal.md)と[10区分の列挙定義](../schemas/rarity.enum.json)を使います。作業コピーを並べた場合の正本は `../7400SeriesCollection/docs/rarity-appraisal.md` です。

公開マスターの `Rarity` は K1 の汎用型番での小口入手性です。未判定は空文字、機能不明の場合は null とします。旧刻印と後継表記を調べ、対応する74系品の評価は含めません。初期収録分は未判定です。

実型番・刻印メーカーごとの `SubRarity` と根拠は[非公開の台帳](../getstarting.example/README.md)で管理します。汎用評価を確定するときは調査日、資料、流通根拠と判定理由を作業記録に残します。

| 型番 | 区分 | 調査記録 |
|---|---|---|
