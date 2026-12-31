# K1 系のレア度

[共通の査定手順](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/rarity-appraisal.md)と[10区分の列挙定義](../schemas/rarity.enum.json)を使います。作業コピーを並べた場合の正本は `../7400SeriesCollection/docs/rarity-appraisal.md` です。

公開マスターの `Rarity` は K1 の汎用型番での小口入手性です。未判定は空文字、機能不明の場合は null とします。旧刻印と後継表記を調べ、対応する74系品の評価は含めません。

実型番・刻印メーカーごとの `SubRarity` と根拠は[非公開の台帳](../getstarting.example/README.md)で管理します。汎用評価を確定するときは調査日、資料、流通根拠と判定理由を作業記録に残します。

全1,591件のうち **Rare 421件（暫定374件）、SuperRare 1件、ManiacRare(SSR) 1件、未判定1,168件** です。判定表の「海外」は日本向けの少量販売を確認できていない暫定評価です。

## 2027-01-01 の追記（JST）

[今回の照合](../work-in-progress/2027-01-01_rarity-next.md)で、未判定のうち17件を暫定 Rare としました。12/31 の一次照合で原綴り・DIP 外形・正の数量表示がそろった型番で、1/1 に販売ページと外形の資料を取り直して確かめています。追加分は全件暫定です。КР1533КП2 は販売ページを取り直せず保留のままです。下表の「1/1」は2027-01-01 JSTの追記です。

## 2026-12-31 の再査定（JST）

[今回の照合](../work-in-progress/2026-12-31_scarcity.md)で200件を初回査定しました。専門流通の198件はDIPに関する根拠がある136件と、平面実装等の非DIP 62件です。К555ИР11А は個人市場に限られた流通から SuperRare、КР1531ИР41 は小口販売の裏付けが取れず ManiacRare(SSR) としました。追加分は全件暫定です。下表の「12/31」は2026-12-31 JSTの追記です。日付別の件数は各調査時点のものです。

## 2026-12-23 の再査定（JST）

85件のうち **Rare 84件、未判定1件** です。Rare のうち47件は国内販売または日本向けの出品を確認しました。残る37件は海外の専門店に流通していますが、**日本の個人が小口で購入できるかは未確認**です。型番別の表で「海外」とした行はすべて暫定評価です。

初回は Rare 71件、未判定14件でした。未判定のうち13件で同じ型番の販売表示を別の専門店でも確認し、専門流通を根拠に暫定 Rare に変更しました。К155ЛА9 は保留です。既存71件は維持しました。К155ИД1 は国内の専門店に複数の外形がありますが、通常流通を裏付ける正規販売網は確認できていません。

### 生産終了と略号

74系と同じく、現廃による見直しは Normal → Normal+、Rare → Abolition(R+)、SuperRare → Maniac(SR+) の各組で行います。**今回、生産終了を確認できた汎用番号は0件**です。末尾に `+` がなくても生産継続を保証しません。旧在庫、欠品、カタログからの欠落、対応する74系品の廃止だけでは `+` を付けません。

- **メーカー掲載あり（9件）**　ИНТЕГРАЛ の[2026年版カタログ](https://integral.by/upload/iblock/e95/tggexcmdh3zu2zv45x0onrg7ats427y3/Catalog_2026.pdf#page=115)（印刷116頁・PDF 115頁）と[注文表](https://integral.by/produktsiya/integralnye-mikroskhemy/standartnye-tsifrovye-logicheskie-ims/ttl-seriya-k155-ekf155/)で一致。2102Ю.14-В は К155ЛА1、К155ЛА8、К155ЛН3、К155ЛР1（К1ЛР551 の後継表記）、К155ТВ1。2103Ю.16-D は К155ИД1、К155ИД10、К155ТМ8。2142.24-А は К155ИД3。旧刻印の供給と量産継続は未確認です。[個人向け案内](https://integral.by/produktsiya/integralnye-mikroskhemy/standartnye-tsifrovye-logicheskie-ims/ttl-seriya-k155-ekf155/k155tm8.html)では商社経由となり、注文表だけで小口在庫は確定できません。
- **現廃不明（76件）**　К155 の残り49件、К555 の24件、КМ155 の2件、К131ЛР3。メーカーの現行供給や汎用番号全体の生産終了を裏付ける資料を確認できませんでした。[К555 の旧索引](https://www.ecworld.ru/support/ssf/K555.htm)は1995年の記録です。

### 販売条件

- **日本向け** は [eBay 192939923276](https://www.ebay.com/itm/192939923276) で日本宛の送料・配送予定が表示され、Model で選べたものです。NOS の全59選択肢のうち46件が選択可、13件が欠品でした。個数は1組の内容数です。ページ全体の販売実績や残数を個々の型番に割り当てていません。
- **国内** は国内専門店の小口販売です。**海外** は複数の専門店で販売表示があるものの、日本向けの条件が分からないものです。数量は確認時の表示で、同じ店の複数ロットや異なる店舗の在庫を合算していません。商品コード、外形、製造年は店の表記です。実品の刻印や外形は個別照合が必要です。
- **保留** の К155ЛА9 は eBay で欠品です。[SN7403N の販売例](https://prom.ua/p1887550799-sn7403n-analog-k155la9.html)は互換名に К155ЛА9 を含みますが、販売対象が違います。К555ЛА9 も別型番です。

### 販売欄の読み方

| 略号 | 参照先と確認した欄 |
|---|---|
| B155 / B555 | Bereka の [155](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory)・[555](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory)。商品コード、販売店表記の外形、在庫表示の順です。[配送案内](https://bereka-radio.com.ua/index.php?route=information/information&information_id=9)はウクライナ国内向けです。 |
| K | [Kemradio](https://kemradio.ru/Otechestvennye_51_101_1001_10001_n_vf.html) の同一型番の在庫欄。[配送案内](https://kemradio.ru/raz2117_136.html)で確認したのはロシア国内向けです。 |
| M | [Метр](https://www.metr-sm.ru/microsxotech/) の小売在庫欄。卸の数量は除いています。 |
| Z | [Западприбор](https://zapadpribor.com/k131lr3/) の在庫・世界配送の案内。日本向け最小数量は未確認です。 |
| J | 国内の [樹脂品](https://la04528673.shop-pro.jp/?pid=183119317)と[セラミック品](https://la04528673.shop-pro.jp/?pid=100749646)。同店の別商品です。 |
| S | Митино S-10 の [S33](https://s-10mitino.ru/s-10/categories/?cat=21826&page=33)・[S34](https://s-10mitino.ru/s-10/categories/?cat=21826&page=34)・[S35](https://s-10mitino.ru/s-10/categories/?cat=21826&page=35)・[S36](https://s-10mitino.ru/s-10/categories/?cat=21826&page=36)・[S67](https://s-10mitino.ru/s-10/categories/?cat=21826&page=67)・[S68](https://s-10mitino.ru/s-10/categories/?cat=21826&page=68)・[S69](https://s-10mitino.ru/s-10/categories/?cat=21826&page=69)・[S70](https://s-10mitino.ru/s-10/categories/?cat=21826&page=70) 頁。商品番号別の在庫表示。[個人販売](https://s-10mitino.ru/s-10/)と[ロシア国内の郵送](https://s-10mitino.ru/s-10/dostavka_pochtoy/)を確認。 |
| P | Радиодетали の [P4](https://radiodetali.perm.ru/general/subcat.php?LP=1&PG=4&gr=1&kID=90)・[P5](https://radiodetali.perm.ru/general/subcat.php?LP=1&PG=5&gr=1&kID=90)・[P10](https://radiodetali.perm.ru/general/subcat.php?LP=1&PG=10&gr=1&kID=90)・[P11](https://radiodetali.perm.ru/general/subcat.php?LP=1&PG=11&gr=1&kID=90) 頁。商品コード別に1個からの価格と在庫を確認。[発送条件](https://radiodetali.perm.ru/general/help.php)に日本向けの明記なし。 |
| L / C | [Radiolux](https://radiolux.com.ua/catalog/3350) は1個から、[個人の最低注文額](https://radiolux.com.ua/delivery)は50フリヴニャ。[CAR-LED](https://car-led.org/ua/p859585685-k155ll1-dip14-analog.html) は最低注文額100フリヴニャ。[配送](https://car-led.org/ua/delivery_info)は両店ともウクライナ国内を確認。 |
| E | [Электродруг の К131ЛР3](https://www.eldr.ru/catalog/elektronnyye-komponenty/mikroskhemy/otechestvennye_mikroskhemy_ru/k131lr3/)。最小注文数と同じロットの在庫を確認。 |

### 型番別の根拠

| 型番 | 区分 | 経路 | eBay のモデルと1組の個数 | 他店の表示・保留理由 |
|---|---|---|---|---|
| К1ЛР551 | Rare | 日本向け | K155LR1 24個（選択可） | B155 #7699 DIP-14 418個、K 22個、後継表記での調査 |
| К131ЛР3 | Rare | 海外 | — | K 3個、Z 在庫表示あり、世界配送の案内、E 1990年品 24個（1個から） |
| К155АГ1 | Rare | 日本向け | K155AG1 16個（選択可） | B155 #7611 DIP-14 270個、K 97個 |
| К155АГ3 | Rare | 日本向け | K155AG3 20個（選択可） | B155 #7612 DIP-14 244個 |
| К155ИД1 | Rare | 国内 | — | J 樹脂31個、セラミック50個 |
| К155ИД3 | Rare | 日本向け | K155ID3 6個（選択可） | K 26個 |
| К155ИД10 | Rare | 日本向け | K155ID10 12個（選択可） | B155 #7617 DIP-16 52個、販売欄の74154はカタログの74145と不一致 |
| К155ИЕ2 | Rare | 海外 | K155IE2 20個（欠品） | K 1個、M 4個 |
| К155ИЕ4 | Rare | 日本向け | K155IE4 20個（選択可） | B155 #7626 DIP-14 104個、K 3個 |
| К155ИЕ5 | Rare | 日本向け | K155IE5 20個（選択可） | B155 #7636 DIP-14 39個 |
| К155ИЕ6 | Rare | 海外 | K155IE6 20個（欠品） | B155 #7637 DIP-16 12個、K 62個、M 35個 |
| К155ИЕ7 | Rare | 日本向け | K155IE7 20個（選択可） | B155 #7638 DIP-16 154個、K 2個 |
| К155ИЕ8 | Rare | 日本向け | K155IE8 20個（選択可） | B155 #7639 DIP-16 162個、K 1個 |
| К155ИЕ9 | Rare | 日本向け | K155IE9 20個（選択可） | B155 #7640 DIP-16 220個 |
| К155ИМ3 | Rare | 日本向け | K155IM3 20個（選択可） | B155 #7642 DIP-16 7個 |
| К155ИП2 | Rare | 日本向け | K155IP2 20個（選択可） | B155 #7644 DIP-14 155個 |
| К155ИР1 | Rare | 日本向け | K155IR1 20個（選択可） | B155 #7647 DIP-14 5個、K 22個 |
| К155ИР13 | Rare | 日本向け | K155IR13 6個（選択可） | S33 #100022432 DIP24-600 Минск 90г 128個、P4 #452 4個 |
| К155КП1 | Rare | 日本向け | K155KP1 12個（選択可） | K 1個 |
| К155КП2 | Rare | 日本向け | K155KP2 16個（選択可） | B155 #7654 DIP-16 517個、K 2個 |
| К155КП5 | Rare | 日本向け | K155KP5 20個（選択可） | B155 #7661 DIP-14 233個、K 4個 |
| К155КП7 | Rare | 日本向け | K155KP7 20個（選択可） | B155 #7662 DIP-16 495個、K 5個 |
| К155ЛА1 | Rare | 日本向け | K155LA1 16個（選択可） | B155 #7663 DIP-14 456個、K 40個 |
| К155ЛА2 | Rare | 日本向け | K155LA2 20個（選択可） | B155 #7670 DIP-14 779個、K 42個 |
| К155ЛА3 | Rare | 日本向け | K155LA3 20個（選択可） | B155 #7671 DIP-14 973個、K 15個 |
| К155ЛА4 | Rare | 日本向け | K155LA4 20個（選択可） | B155 #7672 DIP-14 214個、K 256個 |
| К155ЛА6 | Rare | 日本向け | K155LA6 24個（選択可） | B155 #7673 DIP-14 396個、K 4個 |
| К155ЛА7 | Rare | 日本向け | K155LA7 20個（選択可） | B155 #7674 DIP-14 390個、K 2個 |
| К155ЛА8 | Rare | 日本向け | K155LA8 16個（選択可） | B155 #7675 DIP-14 310個、K 33個 |
| К155ЛА9 | 未判定 | 保留 | K155LA9 14個（欠品） | 同一型番の別の販売と刻印を確認できず |
| К155ЛА10 | Rare | 日本向け | K155LA10 16個（選択可） | S34 #100022452 83г 90個、P4 #37255 6個 |
| К155ЛА11 | Rare | 日本向け | K155LA11 20個（選択可） | B155 #7666 DIP-14 5個 |
| К155ЛА12 | Rare | 日本向け | K155LA12 20個（選択可） | K 1個 |
| К155ЛА13 | Rare | 日本向け | K155LA13 20個（選択可） | B155 #7668 DIP-14 76個 |
| К155ЛД1 | Rare | 日本向け | K155LD1 20個（選択可） | B155 #7677 DIP-14 10個、K 7個 |
| К155ЛЕ1 | Rare | 海外 | K155LE1 14個（欠品） | M 1個、S35 #100022459 Мион DIP14 82-85г 6個、L #2313 9個 |
| К155ЛЕ2 | Rare | 日本向け | K155LE2 10個（選択可） | K 2個 |
| К155ЛЕ3 | Rare | 日本向け | K155LE3 16個（選択可） | B155 #7681 DIP-14 26個 |
| К155ЛЕ4 | Rare | 日本向け | K155LE4 20個（選択可） | B155 #7682 DIP-14 25個 |
| К155ЛЕ6 | Rare | 日本向け | K155LE6 20個（選択可） | P5 #33224 2個 |
| К155ЛИ1 | Rare | 海外 | K155Li1 16個（欠品） | B155 #7684 DIP-14 285個、K 9個 |
| К155ЛЛ1 | Rare | 海外 | K155LL1 16個（欠品） | M 11個、C #859585685 DIP14 在庫表示あり（数量不明） |
| К155ЛН1 | Rare | 海外 | K155LN1 14個（欠品） | B155 #7688 DIP-14 10個、K 23個、M 10個 |
| К155ЛН2 | Rare | 海外 | K155LN2 14個（欠品） | M 13個、S36 #100022469 Азон 92г 31個、P5 #51682 3個 |
| К155ЛН3 | Rare | 海外 | K155LN3 14個（欠品） | K 3個、S36 #100032540 DIP14 Минск 07г 75個、P5 #42009 11個 |
| К155ЛН5 | Rare | 日本向け | K155LN5 16個（選択可） | B155 #7691 DIP-14 125個 |
| К155ЛП4 | Rare | 日本向け | K155LP4 8個（選択可） | 日本向けの出品1件のみ |
| К155ЛП5 | Rare | 日本向け | K155LP5 20個（選択可） | B155 #7695 DIP-14 529個、K 10個 |
| К155ЛП9 | Rare | 海外 | K155LP9 12個（欠品） | B155 #7698 DIP-14 40個、S36 #100022478 Минск 92г 53個 |
| К155ЛР3 | Rare | 日本向け | K155LR3 24個（選択可） | B155 #7702 DIP-14 146個、K 8個 |
| К155РЕ3 | Rare | 日本向け | K155RE3 16個（選択可） | B155 #7709 DIP-16 179個 |
| К155РУ1 | Rare | 日本向け | K155RU1 16個（選択可） | B155 #7712 DIP-14 233個、K 6個 |
| К155РУ2 | Rare | 海外 | K155RU2 16個（欠品） | B155 #7713 DIP-14 23個、K 45個、P5 #37925 7個、[S37](https://s-10mitino.ru/s-10/categories/?cat=21826&page=37) #100022493 の DIP16 表記と B155 の DIP-14 表記は要照合 |
| К155ТВ1 | Rare | 日本向け | K155TV1 20個（選択可） | B155 #7716 DIP-14 328個 |
| К155ТЛ1 | Rare | 海外 | K155TL1 12個（欠品） | B155 #7719 DIP-14 10個、K 35個、M 20個 |
| К155ТЛ2 | Rare | 日本向け | K155TL2 16個（選択可） | B155 #7720 DIP-14 4個 |
| К155ТМ2 | Rare | 日本向け | K155TM2 20個（選択可） | B155 #7722 DIP-14 122個 |
| К155ТМ7 | Rare | 日本向け | K155TM7 20個（選択可） | B155 #7724 DIP-14 326個、P5 #489 5個、[S38](https://s-10mitino.ru/s-10/categories/?cat=21826&page=38) #100033759 は DIP16 表記、外形は要照合 |
| К155ТМ8 | Rare | 海外 | K155TM8 20個（欠品） | K 3個、M 4個 |
| К555ИД7 | Rare | 海外 | — | K 6個、M 5個 |
| К555ИЕ2 | Rare | 海外 | — | B555 #13473 DIP-14 528個、K 4個 |
| К555ИЕ5 | Rare | 海外 | — | B555 #13474 DIP-14 1185個、K 7個 |
| К555ИЕ6 | Rare | 海外 | — | K 3個、S67 #100023043 89-91г 668個、P10 #732 43個 |
| К555ИЕ7 | Rare | 海外 | — | B555 #13477 DIP-16 144個、K 4個 |
| К555ИЕ10 | Rare | 海外 | — | B555 #13461 DIP-16 358個、K 8個 |
| К555ИР22 | Rare | 海外 | — | K 2個、M 32個 |
| К555ИР23 | Rare | 海外 | — | K 1個、S68 #100023062 Мезон 91г 58個、P11 #750 66個 |
| К555КП2 | Rare | 海外 | — | B555 #13503 DIP-16 553個、S68 #100023067 91г 146個、P11 #753 10個 |
| К555КП7 | Rare | 海外 | — | B555 #13504 DIP-16 165個、K 2個 |
| К555ЛА1 | Rare | 海外 | — | B555 #13505 DIP-14 513個、K 5個 |
| К555ЛА2 | Rare | 海外 | — | B555 #13510 DIP-14 381個、K 55個、K 18個 |
| К555ЛА3 | Rare | 海外 | — | B555 #13512 DIP-14 331個、K 3個 |
| К555ЛА4 | Rare | 海外 | — | B555 #13513 DIP-14 730個、K 1個 |
| К555ЛА9 | Rare | 海外 | — | B555 #13515 DIP-14 30個、S69 #100023081 DIP14 Мезон 93г 47個、P11 #766 70個、L #2312 1個 |
| К555ЛЕ1 | Rare | 海外 | — | B555 #13516 DIP-14 524個、P11 #772 1103個、L #2314 2個 |
| К555ЛИ1 | Rare | 海外 | — | K 4個、S69 #100023087 93г 218個、P11 #775 239個、L #2316 80個 |
| К555ЛЛ1 | Rare | 海外 | — | K 2個、M 73個 |
| К555ЛН1 | Rare | 海外 | — | B555 #13524 DIP-14 638個、K 3個 |
| К555ЛП5 | Rare | 海外 | — | B555 #13526 DIP-14 893個、S70 #100023097 91г 272個 |
| К555ЛП8 | Rare | 海外 | — | B555 #13527 DIP-14 187個、K 2個 |
| К555ТВ9 | Rare | 海外 | — | B555 #6245 DIP-16 131個、S70 #100023106 Мион 89г 23個、P11 #793 13個、L #2331 2個 |
| К555ТЛ2 | Rare | 海外 | — | B555 #13536 DIP-14 834個、B555 #13537 DIP-14 160個、K 1個 |
| К555ТМ2 | Rare | 海外 | — | B555 #13538 DIP-14 466個、K 1個、M 50個 |
| КМ155ИД4 | Rare | 日本向け | KM155ID4 20個（選択可） | P4 #153672 1個 |
| КМ155ЛП8 | Rare | 日本向け | KM155LP8 20個（選択可） | P5 #147241 1個 |

## 2026-12-30 の対照表追加分（JST）

追加1,506件のうち、海外専門店で原綴り・DIP 外形・単価・正の数量表示を確認し、別店での型番掲載または外形資料の裏付けがある122件を暫定 Rare としました。Bereka 89件、Митино С-10 33件で、表示数量は合算しません。記載の数量と価格は販売サイトの表示で、実在庫、現物の刻印メーカー、日本への個人向け配送、生産終了は未確認です。

残る1,384件は未判定です。販売情報を照合した161件は外形の相違や掲載情報の不足等で保留、ほか1,223件は個別の入手性を未査定です。資料の端子数と現物の一致や74系との置換は保証しません。

| 型番 | 評価 | 経路 | 販売表示 | 理由 |
|---|---|---|---|---|
| 130ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 130ЛА2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 130ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 130ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 130ЛА6 | 未判定 | 保留 | [Метр](https://www.metr-sm.ru/microsxotech/) | 外形または価格を未確認 |
| 130ЛД1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 130ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 130ЛР1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 130ЛР3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 130ЛР4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 130ТВ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 130ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133АГ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИВ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИД1 | 未判定 | 保留 | [Метр](https://www.metr-sm.ru/microsxotech/) | 外形または価格を未確認 |
| 133ИД3 | 未判定 | 保留 | [Метр](https://www.metr-sm.ru/microsxotech/) | 外形または価格を未確認 |
| 133ИД4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИД10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИД24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИЕ2 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Радиодетали Пермь #94360](https://radiodetali.perm.ru/general/page_elem.php?id=94360&gr=1&kID=90)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2492.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Радиодетали Пермь 1個 210,00 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ИЕ4 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_133/133ie4_fp14_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2493.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 1個 134.4 ₽ FP14 ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ИЕ5 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29289)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2494.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Элемент 1個 290,00 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ИЕ6 | Rare | 海外 | [Kozak 402.16-6](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_133/133ie6_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product29293)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2495.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 2個 768 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 133ИЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИЕ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИЕ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИЕ14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИЕ201 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИЕ401 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИЕ501 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИМ1 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_133/133im1_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product40901)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2498.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 17個 768 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ИМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИМ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИП2 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory) | 外形または価格を未確認 |
| 133ИП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИР1 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29297)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2500.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Элемент 8個 250,00 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ИР13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИР15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ИР32 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛА1 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Bereka #31082](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory)・[Радиодетали Пермь #32741](https://radiodetali.perm.ru/general/page_elem.php?id=32741&gr=1&kID=90)・[Элемент](https://element-chel.ru/catalog/group871/product40854)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2504.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 2個 85.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ЛА2 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Радиодетали Пермь](https://radiodetali.perm.ru/general/page_elem.php?id=100006732&gr=1&kID=90)・[Элемент](https://element-chel.ru/catalog/group871/product44421)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2505.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Радиодетали Пермь 2個 210,00 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ЛА3 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Bereka #95634](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory)・[Радиодетали Пермь](https://radiodetali.perm.ru/general/page_elem.php?id=100009415&gr=1&kID=90)・[Элемент](https://element-chel.ru/catalog/group871/product48088)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2506.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 7個 85.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ЛА4 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Bereka #31086](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory)・[Радиодетали Пермь](https://radiodetali.perm.ru/general/page_elem.php?id=100002623&gr=1&kID=90)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2507.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 13個 85.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ЛА6 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Bereka #95628](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_133/133la6_mikroskhema/)・[Радиодетали Пермь](https://radiodetali.perm.ru/general/page_elem.php?id=100006734&gr=1&kID=90)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2508.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 10個 85.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ЛА8 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Bereka #32](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory)・[Элемент](https://element-chel.ru/catalog/group871/product44420)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2510.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 2個 80.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ЛА10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛА11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛА12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛД1 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Bereka #95058](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_133/133ld1-mikroskhema-1770978746/)・[Элемент](https://element-chel.ru/catalog/group871/product29307)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2512.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 1個 80.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛЕ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛЕ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛЕ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛН2 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory) | 外形または価格を未確認 |
| 133ЛН3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛН5 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory) | 外形または価格を未確認 |
| 133ЛП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛП8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛП9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ЛР1 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Bereka #382](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory)・[Элемент](https://element-chel.ru/catalog/group871/product29308)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2518.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 3個 80.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ЛР3 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29309)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2519.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Элемент 48個 420,00 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ЛР4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ПП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ПР6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ПР7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133РП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133РП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133РУ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133РУ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133СП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ТВ1 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Bereka #383](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory)・[Радиодетали Пермь #33200](https://radiodetali.perm.ru/general/page_elem.php?id=33200&gr=1&kID=90)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2525.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 8個 80.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ТВ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ТЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ТЛ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ТМ2 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_133/133tm2-mikroskhema-1981g-1723619164/)・[Bereka #31085](https://bereka-radio.com.ua/index.php?path=12000_95012&route=product%2Fcategory)・[Радиодетали Пермь #148318](https://radiodetali.perm.ru/general/page_elem.php?id=148318&gr=1&kID=90)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2526.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 40個 208.8 ₽ FP14 ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ТМ5 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh13.htm)・[Радиодетали Пермь](https://radiodetali.perm.ru/general/page_elem.php?id=100006733&gr=1&kID=90)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2527.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Радиодетали Пермь 1個 210,00 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 133ТМ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 133ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ГГ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИД7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИД14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИЕ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИЕ14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИЕ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИЕ16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИЕ17 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИЕ18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИР12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИР22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ИР24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530КП11 | Rare | 海外 | [Kozak 402.16-16](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_530/530kp11_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3353.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 1個 685.15 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 530КП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛА2 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12033&route=product%2Fcategory) | 外形または価格を未確認 |
| 530ЛА3 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_530/530la3_mikroskhema_2002g/)・[Элемент](https://element-chel.ru/catalog/group871/product32616)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/24317.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 6個 374.4 ₽ ／ iElectronic 在庫表示・数量なし 150 ₽ 401.14 |
| 530ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛА9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛА12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛА13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛН1 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_530/530ln1-mikroskhema-1746445204/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3355.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 9個 1370.3 ₽ ／ iElectronic 在庫表示・数量なし 150 ₽ 401.14 |
| 530ЛН2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛР10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ЛР11 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_530/530lr11_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3357.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 35個 570.96 ₽ ／ iElectronic 在庫表示・数量なし 150 ₽ 401.14 |
| 530РУ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530СП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ТВ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ТВ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ТВ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ТЛ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ТМ2 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Bereka #516](https://bereka-radio.com.ua/index.php?path=12000_12033&route=product%2Fcategory)・[Kemradio](https://kemradio.ru/530TM2_50235t.html)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_530/530tm2_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product32621)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3359.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 1個 95.00 UAH ／ iElectronic 在庫表示・数量なし 150 ₽ 401.14 |
| 530ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 530ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533АГ3 | Rare | 海外 | [Kozak 402.16-6](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533ag3_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3423.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 2個 572.8 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 533АГ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533АП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533АП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ВЖ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИВ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИВ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИВ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИД3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИД4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИД5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИД6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИД7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИД10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИД18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ5 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533ie5_mikroskhema_nikel/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3427.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 3個 572.8 ₽ ／ iElectronic 在庫表示・数量なし 300 ₽ 401.14 |
| 533ИЕ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ9 | Rare | 海外 | [Kozak 402.16-6](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533ie9_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3430.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 30個 685.15 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 533ИЕ10 | Rare | 海外 | [Kozak 402.16-6](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Bereka #17843](https://bereka-radio.com.ua/index.php?path=12000_12033&route=product%2Fcategory)・[Элемент](https://element-chel.ru/catalog/group871/product38516)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3431.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 10個 25.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 533ИЕ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ17 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ19 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИЕ20 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИК4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИМ5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИМ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИМ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИП8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИП9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР11А | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР16 | Rare | 海外 | [Kozak 401.14-52](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533ir16_mikroskhema_200_g/)・[Элемент](https://element-chel.ru/catalog/group871/product47389)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3432.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 20個 870.98 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ИР22 | Rare | 海外 | [Kozak 4118.24-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533ir22_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product32663)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3433.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 22個 551.2 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 4118.24 |
| 533ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР25 | Rare | 海外 | [Kozak 402.16-33](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533ir25_mikroskhema_nikel/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3434.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 54個 228.38 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 533ИР26 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР27 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР28 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР29 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР30 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР32 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ИР35 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533КП11 | Rare | 海外 | [Kozak 402.16-32](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533kp11_mikroskhema_nikel/)・[Элемент](https://element-chel.ru/catalog/group871/product32670)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3438.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 14個 228.38 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 533КП11А | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533КП12 | Rare | 海外 | [Kozak 402.16-32](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533kp12_mikroskhema_nikel/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3439.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 3個 228.38 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 533КП13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533КП14А | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533КП20 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛА1 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533la1_mikroskhema_5/)・[Элемент](https://element-chel.ru/catalog/group871/product32676)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3440.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 22個 551.2 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ЛА2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛА3 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/533LA3-4-logicheskih-elementa-2I-NE-SN54LS00-Au_50250t.html)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533la3_mikroskhema_nikel/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3442.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Kemradio 3個 300 RUB ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ЛА4 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533la4_mikroskhema_5/)・[Элемент](https://element-chel.ru/catalog/group871/product32682)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/24322.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 5個 551.2 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ЛА6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛА9 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Bereka #549](https://bereka-radio.com.ua/index.php?path=12000_12033&route=product%2Fcategory)・[Элемент](https://element-chel.ru/catalog/group871/product32684)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3445.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 7個 72.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ЛА10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛА11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛА12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛА13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛЕ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛИ1 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Bereka #540](https://bereka-radio.com.ua/index.php?path=12000_12033&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533li1_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product32685)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3449.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 6個 65.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ЛИ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛИ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛИ6 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12033&route=product%2Fcategory) | 外形または価格を未確認 |
| 533ЛЛ1 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Bereka #546](https://bereka-radio.com.ua/index.php?path=12000_12033&route=product%2Fcategory)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3453.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 3個 75.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ЛЛ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛН1 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533ln1_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3454.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 2個 572.8 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ЛН2 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Bereka #550](https://bereka-radio.com.ua/index.php?path=12000_12033&route=product%2Fcategory)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3455.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 3個 75.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ЛН7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛП8 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533lp8_mikroskhema_nikel_2/)・[Элемент](https://element-chel.ru/catalog/group871/product32693)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3458.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 10個 551.2 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ЛП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛП13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛР4 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Элемент](https://element-chel.ru/catalog/group871/product32697)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3457.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Элемент 5個 222,00 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛР13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ЛР401 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533СП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ТВ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ТВ9 | Rare | 海外 | [Kozak 402.16-33](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533tv9_mikroskhema_5/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3460.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 27個 551.2 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 533ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ТМ2 | Rare | 海外 | [Kozak 401.14-4](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533tm2_fp14_mikroskhema_ni/)・[Элемент](https://element-chel.ru/catalog/group871/product38521)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3462.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 2個 572.8 ₽ FP14 ／ iElectronic 在庫表示・数量なし 200 ₽ 401.14 |
| 533ТМ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ТМ9 | Rare | 海外 | [Kozak 402.16-32](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Элемент](https://element-chel.ru/catalog/group871/product32704)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3463.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Элемент 41個 390,00 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 533ТМ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 533ТР2 | Rare | 海外 | [Kozak 402.16-32](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_533/533tr2_mikroskhema_2/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3464.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 19個 551.2 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 564ГГ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 564ИД1 | Rare | 海外 | [Kozak 402.16-23](https://www.inp.nsk.su/~kozak/adv/advh20.htm)・[Элемент](https://element-chel.ru/catalog/group871/product40851)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3712.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Элемент 2個 360,00 ₽ ／ iElectronic 在庫表示・数量なし 300 ₽ 402.16 |
| 564ИЕ9 | Rare | 海外 | [Kozak 402.16-32](https://www.inp.nsk.su/~kozak/adv/advh20.htm)・[Элемент](https://element-chel.ru/catalog/group871/product33095)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3717.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Элемент 18個 336,00 ₽ ／ iElectronic 在庫表示・数量なし 300 ₽ 402.16 |
| 564ИЕ15 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12034&route=product%2Fcategory) | 外形または価格を未確認 |
| 564ИР2 | Rare | 海外 | [Kozak 402.16-23](https://www.inp.nsk.su/~kozak/adv/advh20.htm)・[Bereka #100147](https://bereka-radio.com.ua/index.php?path=12000_12034&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_564/564ir2_mikroskhema_5/)・[Элемент](https://element-chel.ru/catalog/group871/product33103)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3731.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 2個 95.00 UAH ／ iElectronic 在庫表示・数量なし 300 ₽ 402.16 |
| 564ИР16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 564КП1 | Rare | 海外 | [Kozak 402.16-23](https://www.inp.nsk.su/~kozak/adv/advh20.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_564/564kp1_mikroskhema_1991g/)・[Элемент](https://element-chel.ru/catalog/group871/product40792)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3738.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 1個 284.8 ₽ ／ iElectronic 在庫表示・数量なし 300 ₽ 402.16 |
| 564КП2 | Rare | 海外 | [Kozak 402.16-23](https://www.inp.nsk.su/~kozak/adv/advh20.htm)・[Bereka #100199](https://bereka-radio.com.ua/index.php?path=12000_12034&route=product%2Fcategory)・[Kemradio](https://kemradio.ru/564KP2-Au_50345t.html)・[Митино С-10 #100035240](https://s-10mitino.ru/s-10/position/?pos=100035240)・[Элемент](https://element-chel.ru/catalog/group871/product33106)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3739.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 4個 95.00 UAH ／ iElectronic 在庫表示・数量なし 300 ₽ 402.16 |
| 564КТ3 | Rare | 海外 | [Kozak 401.14-5](https://www.inp.nsk.su/~kozak/adv/advh20.htm)・[Bereka #5988](https://bereka-radio.com.ua/index.php?path=12000_12034&route=product%2Fcategory)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3741.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 3個 85.00 UAH ／ iElectronic 在庫表示・数量なし 300 ₽ 401.14 |
| 564ЛЕ6 | Rare | 海外 | [Kozak 401.14-1В](https://www.inp.nsk.su/~kozak/adv/advh20.htm)・[Bereka #96847](https://bereka-radio.com.ua/index.php?path=12000_12034&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_564/564le6_1kle6_os_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product33117)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3748.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 5個 90.00 UAH ／ iElectronic 在庫表示・数量なし 300 ₽ 401.14 |
| 564ЛН2 | Rare | 海外 | [Kozak 401.14-5](https://www.inp.nsk.su/~kozak/adv/advh20.htm)・[Bereka #100179](https://bereka-radio.com.ua/index.php?path=12000_12034&route=product%2Fcategory)・[Kemradio](https://kemradio.ru/564LN2--CD4049A_50347t.html)・[Митино С-10 #100023188](https://s-10mitino.ru/s-10/position/?pos=100023188)・[Элемент](https://element-chel.ru/catalog/group871/product33122)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3752.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 1個 88.00 UAH ／ iElectronic 在庫表示・数量なし 500 ₽ 401.14 |
| 564ПР1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 564ПУ4 | Rare | 海外 | [Kozak 402.16-32](https://www.inp.nsk.su/~kozak/adv/advh20.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_564/564pu4_fp16_mikroskhema_5/)・[Bereka #97020](https://bereka-radio.com.ua/index.php?path=12000_12034&route=product%2Fcategory)・[Элемент](https://element-chel.ru/catalog/group871/product33129)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3759.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 20個 270.4 ₽ FP16 ／ iElectronic 在庫表示・数量なし 300 ₽ 402.16 |
| 589АП16 | Rare | 海外 | [Bereka #14036](https://bereka-radio.com.ua/index.php?path=12000_12031&route=product%2Fcategory)・[Элемент](https://element-chel.ru/catalog/group871/product31054) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 33個 15.00 UAH DIP-16 |
| 589ИК14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 589ИР12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1526ИД1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1526ИЕ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1526ИР2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1526КП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1526КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1526ЛН2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1526ПР1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1530ЛА20 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1530ЛИ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531АП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531АП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИД7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИД14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИЕ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИЕ18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИМ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИР8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИР22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИР40 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИР41 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ИР42 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531КП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531КП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ЛР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531СП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ТВ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ТВ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ТВ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1531ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533АГ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533АП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533АП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533АП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533АП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533АП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533АП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533АП17 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИД3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИД4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИД7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИЕ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИЕ5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИЕ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИЕ9 | Rare | 海外 | [Kozak 402.16-3](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29662)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4272.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Элемент 8個 408,00 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 1533ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИЕ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИЕ18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР26 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР27 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР29 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР32 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР33 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР34 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР35 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР37 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ИР38 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533КП2 | Rare | 海外 | [Kozak 402.16-32](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29720)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4282.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Элемент 4個 408,00 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 1533КП7 | Rare | 海外 | [Kozak 402.16-32](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/1533kp7_mikroskhema_2008g/)・[Элемент](https://element-chel.ru/catalog/group871/product29722)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4283.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 40個 264.8 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 1533КП11 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) | 外形または価格を未確認 |
| 1533КП11А | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533КП12 | Rare | 海外 | [Kozak 402.16-33](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Bereka #8486](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/1533kp12_mikroskhema_1989g/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4277.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Bereka 3個 105.00 UAH ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 1533КП13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533КП14 | Rare | 海外 | [Kozak 402.16-33](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29709)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4279.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Элемент 1個 390,00 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 1533КП14А | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533КП15 | Rare | 海外 | [Kozak 402.16-32](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/1533kp15_mikroskhema_2010g/)・[Элемент](https://element-chel.ru/catalog/group871/product29714)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4280.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 5個 234.4 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 1533КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛА1 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) | 外形または価格を未確認 |
| 1533ЛА2 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) | 外形または価格を未確認 |
| 1533ЛА3 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) | 外形または価格を未確認 |
| 1533ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛА8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛА9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛА10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛА13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛЕ1 | 未判定 | 保留 | [Метр](https://www.metr-sm.ru/microsxotech/) | 外形または価格を未確認 |
| 1533ЛЕ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛИ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛИ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛИ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛЛ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛН2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛН8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛП8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛР4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ЛР13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533СП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ТВ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ТВ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ТВ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ТВ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ТМ2 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) | 外形または価格を未確認 |
| 1533ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1533ТМ9 | Rare | 海外 | [Kozak 402.16-32](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/1533tm9-mikroskhema-bk0-347-364-24tu--1744107782/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4299.html) | 12/31　非DIP。販売店と外形表で4系のケース番号が一致。Ай-Пи Электрон 10個 2160 ₽ ／ iElectronic 在庫表示・数量なし 200 ₽ 402.16 |
| 1533ТР2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1554АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1554ИД4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1554ИЕ19 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1554ИР35 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1554КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1554ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1554ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1554ЛР13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1554ТВ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1554ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564АГ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИВ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИД3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИД7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИЕ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИЕ19 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИР8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ИР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564КП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564КП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564КП13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛА2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛЕ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛЕ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛН7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛП13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ПУ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ПУ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564СП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ТВ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ТМ5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ТМ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1564ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1594ИД4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1594ИЕ19 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1594ИП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1594ЛА2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| 1594ЛП8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И133ИМ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И133ИМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И133ИМ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И133ИР1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И133ЛА11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И133ЛА12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И133ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И133ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И133ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И133ТМ5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И133ТМ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И533ИД5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| И1533КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К131ЛА1 | Rare | 海外 | [Bereka 8402](https://bereka-radio.com.ua/index.php?path=12000_97927&route=product%2Fcategory) DIP-14、58個・4.00 UAH | 海外専門店で販売。照合先 [Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/K131LA1_50019t.html) |
| К131ЛА2 | Rare | 海外 | [Bereka #8405](https://bereka-radio.com.ua/index.php?path=12000_97927&route=product%2Fcategory)・[Chip Center](https://chip-center.ru/product/k131la2-mikroshema-dip14-rossiya/) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。Bereka 40個 DIP-14 ／ Chip Center は DIP-14 の表記だけを採用 |
| К131ЛА3 | Rare | 海外 | [Bereka 8404](https://bereka-radio.com.ua/index.php?path=12000_97927&route=product%2Fcategory) DIP-14、5個・4.00 UAH | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/K131LA3_50020t.html) |
| К131ЛА4 | Rare | 海外 | [Bereka #8406](https://bereka-radio.com.ua/index.php?path=12000_97927&route=product%2Fcategory)・[Элемент](https://element-chel.ru/catalog/group871/product29266)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2478.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 13個 4.00 UAH DIP-14 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| К131ЛА6 | Rare | 海外 | [Bereka 8407](https://bereka-radio.com.ua/index.php?path=12000_97927&route=product%2Fcategory) DIP-14、7個・4.00 UAH | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/K131LA6_50021t.html) |
| К131ЛД1 | Rare | 海外 | [Bereka #8408](https://bereka-radio.com.ua/index.php?path=12000_97927&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_131/k131ld1_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product29270)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2480.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 28個 4.00 UAH DIP-14 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| К131ЛН1 | Rare | 海外 | [Bereka #8409](https://bereka-radio.com.ua/index.php?path=12000_97927&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_131/k131ln1_dip14_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product29271)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/24227.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 16個 4.00 UAH DIP-14 ／ Ай-Пи Электрон 13個 47.2 ₽ DIP14 |
| К131ЛР1 | Rare | 海外 | [Bereka #8410](https://bereka-radio.com.ua/index.php?path=12000_97927&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_131/k131lr1_mikroskhema/)・[Радиодетали Пермь #41993](https://radiodetali.perm.ru/general/page_elem.php?id=41993&gr=1&kID=90)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2481.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 5個 4.00 UAH DIP-14 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| К131ЛР4 | Rare | 海外 | [Bereka #8412](https://bereka-radio.com.ua/index.php?path=12000_97927&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_131/k131lr4_dip14_mikroskhema/) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 1個 4.00 UAH DIP-14 ／ Ай-Пи Электрон 67個 43.2 ₽ DIP14 |
| К131ТВ1 | Rare | 海外 | [Bereka #8413](https://bereka-radio.com.ua/index.php?path=12000_97927&route=product%2Fcategory)・[Радиодетали Пермь #56051](https://radiodetali.perm.ru/general/page_elem.php?id=56051&gr=1&kID=90) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 2個 4.00 UAH DIP-14 |
| К131ТМ2 | Rare | 海外 | [Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_131/k131tm2_mikroskhema/)・[Радиодетали Пермь #56048](https://radiodetali.perm.ru/general/page_elem.php?id=56048&gr=1&kID=90)・[Элемент](https://element-chel.ru/catalog/group871/product29273)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2484.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Ай-Пи Электрон 1個 54.4 ₽ ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| К155ИВ1 | Rare | 海外 | [Митино С-10 100037326](https://s-10mitino.ru/s-10/position/?pos=100037326) DIP-16、63個・170.00р. | 海外専門店で販売。照合先 [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory)・[Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100032546)・[Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100037327)・[Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100037330)・[Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100037329)・[Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100037328)・[Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022406)・[Метр](https://www.metr-sm.ru/microsxotech/) |
| К155ИД4 | Rare | 海外 | [Bereka 7620](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) DIP-16、348個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022410)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/K155ID4_50110t.html) |
| К155ИД24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К155ИЕ14 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) | 外形の裏付けが販売1店に限られる |
| К155ИМ1 | Rare | 海外 | [Митино С-10 #100035149](https://s-10mitino.ru/s-10/position/?pos=100035149)・[Радиодетали Пермь #34685](https://radiodetali.perm.ru/general/page_elem.php?id=34685&gr=1&kID=90)・[Элемент](https://element-chel.ru/catalog/group871/product29925)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2778.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Митино С-10 295個 115.00р. DIP-14 ／ iElectronic 在庫表示・数量なし 30 ₽ DIP14 |
| К155ИМ2 | Rare | 海外 | [Bereka #7641](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory)・[Радиодетали Пермь #37258](https://radiodetali.perm.ru/general/page_elem.php?id=37258&gr=1&kID=90)・[Элемент](https://element-chel.ru/catalog/group871/product29928)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2779.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Bereka 107個 8.00 UAH ／ iElectronic 在庫表示・数量なし 30 ₽ DIP14 |
| К155ИП3 | Rare | 海外 | [Элемент](https://element-chel.ru/catalog/group871/product29939)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2782.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 18個 96,00 ₽ ／ iElectronic 在庫表示・数量なし 30 ₽ DIP24 |
| К155ИП4 | Rare | 海外 | [Bereka #7646](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_155/k155ip4_mikroskhema/)・[Радиодетали Пермь #37192](https://radiodetali.perm.ru/general/page_elem.php?id=37192&gr=1&kID=90)・[Элемент](https://element-chel.ru/catalog/group871/product29941)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2783.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 3個 10.00 UAH DIP-16 ／ iElectronic 在庫表示・数量なし 30 ₽ DIP16 |
| К155ИР15 | Rare | 海外 | [Bereka 7649](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) DIP-16、47個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022433)・[Kemradio](https://kemradio.ru/K155IR15_50117t.html) |
| К155ИР32 | Rare | 海外 | [Bereka 7651](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) DIP-16、189個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022434)・[Kemradio](https://kemradio.ru/K155IR32_50119t.html) |
| К155ЛА10В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К155ЛЛ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К155ЛН5А | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К155ЛН5В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К155ЛН6 | Rare | 海外 | [Bereka 7692](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) DIP-16、12個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022473)・[Kemradio](https://kemradio.ru/K155LN6_50139t.html) |
| К155ЛН7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К155ЛП8 | Rare | 海外 | [Bereka 7697](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) DIP-14、214個・6.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022477)・[Метр](https://www.metr-sm.ru/microsxotech/) |
| К155ЛП9А | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К155ЛП9В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К155ЛП10 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) | 端子数の記載が不一致 |
| К155ЛП11 | Rare | 海外 | [Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_155/k155lp11_dip16_mikroskhema/)・[Митино С-10 #100022481](https://s-10mitino.ru/s-10/position/?pos=100022481)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2833.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 29個 14.4 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 30 ₽ DIP16 |
| К155ЛР4 | Rare | 海外 | [Bereka 7703](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) DIP-14、145個・5.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022484)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/K155LR4_50145t.html) |
| К155ПР6 | Rare | 海外 | [Bereka 7704](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) DIP-16、30個・6.00 UAH | 海外専門店で販売。照合先 [Метр](https://www.metr-sm.ru/microsxotech/) |
| К155ПР7 | Rare | 海外 | [Bereka 7705](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) DIP-16、60個・6.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100033168)・[Метр](https://www.metr-sm.ru/microsxotech/) |
| К155РП1 | Rare | 海外 | [Элемент](https://element-chel.ru/catalog/group871/product30164)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2845.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 22個 82,00 ₽ ／ iElectronic 在庫表示・数量なし 30 ₽ DIP16 |
| К155РП3 | Rare | 海外 | [Элемент](https://element-chel.ru/catalog/group871/product30165)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2846.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 18個 20,00 ₽ ／ iElectronic 在庫表示・数量なし 30 ₽ DIP24 |
| К155РУ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К155СП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К155ТВ15 | Rare | 海外 | [Bereka 7717](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) DIP-16、193個・6.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022496)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/K155TV15_50148t.html) |
| К155ТЛ3 | Rare | 海外 | [Митино С-10 #100022499](https://s-10mitino.ru/s-10/position/?pos=100022499)・[Элемент](https://element-chel.ru/catalog/group871/product30187)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2856.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 134個 115.00р. ／ iElectronic 在庫表示・数量なし 30 ₽ DIP14 |
| К155ТМ5 | Rare | 海外 | [Митино С-10 #100022503](https://s-10mitino.ru/s-10/position/?pos=100022503)・[Элемент](https://element-chel.ru/catalog/group871/product30198)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/2858.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 10個 115.00р. ／ iElectronic 在庫表示・数量なし 30 ₽ DIP14 |
| К176ИД1 | Rare | 海外 | [Bereka 13741](https://bereka-radio.com.ua/index.php?path=12000_12027&route=product%2Fcategory) DIP-16、144個・6.00 UAH | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/K176ID1_50175t.html) |
| К176ИЕ1 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12027&route=product%2Fcategory) | 機能資料が一致せず判定を保留 |
| К176ИЕ8 | Rare | 海外 | [Bereka 13753](https://bereka-radio.com.ua/index.php?path=12000_12027&route=product%2Fcategory) DIP-16、371個・7.00 UAH | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/K176IE8_50182t.html) |
| К176ИР2 | Rare | 海外 | [Bereka #13756](https://bereka-radio.com.ua/index.php?path=12000_12027&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_176/k176ir2_dip16_mikroskhema_1/)・[Элемент](https://element-chel.ru/catalog/group871/product42219)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3010.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 278個 8.00 UAH DIP-16 ／ Ай-Пи Электрон 14個 38.4 ₽ DIP16 |
| К176КТ1 | Rare | 海外 | [Bereka 13760](https://bereka-radio.com.ua/index.php?path=12000_12027&route=product%2Fcategory) DIP-14、148個・5.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh20.htm) |
| К176ЛЕ6 | Rare | 海外 | [Bereka 13766](https://bereka-radio.com.ua/index.php?path=12000_12027&route=product%2Fcategory) DIP-14、64個・7.00 UAH | 海外専門店で販売。照合先 [Метр](https://www.metr-sm.ru/microsxotech/) |
| К531АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ВА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ВГ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ВС1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ГГ1 | 未判定 | 保留 | [Kemradio](https://kemradio.ru/K531GG1-SN74S124N_50237t.html) | 外形または価格を未確認 |
| К531ИД7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИД14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИЕ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИЕ14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИЕ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИЕ16 | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022955) | 外形または価格を未確認 |
| К531ИЕ17 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИЕ18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИК2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИП5 | 未判定 | 保留 | [Kemradio](https://kemradio.ru/K531IP5_50238t.html) | 外形または価格を未確認 |
| К531ИР11 | 未判定 | 保留 | [Kemradio](https://kemradio.ru/K531IR11_50239t.html) | 外形または価格を未確認 |
| К531ИР12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИР22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИР24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ИР35 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531КП2 | 未判定 | 保留 | [Kemradio](https://kemradio.ru/K531KP2_50242t.html) | 外形または価格を未確認 |
| К531КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531КП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531КП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛА2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛА3 | 未判定 | 保留 | [Kemradio](https://kemradio.ru/K531LA3_50244t.html) | 外形または価格を未確認 |
| К531ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛА9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛА12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛА13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛА19 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛН2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛР10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531РУ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531РУ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531РУ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531РУ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531СП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ТВ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ТВ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ТЛ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К531ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555АГ3 | 未判定 | 保留 | [Метр](https://www.metr-sm.ru/microsxotech/) | 外形または価格を未確認 |
| К555АГ3В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555АГ4 | Rare | 海外 | [Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Элемент](https://element-chel.ru/catalog/group871/product32785)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3531.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 21個 50,00 ₽ ／ iElectronic 在庫表示・数量なし 60 ₽ DIP16 |
| К555АП3 | Rare | 海外 | [Kozak 2140Ю.20-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Митино С-10 #100023032](https://s-10mitino.ru/s-10/position/?pos=100023032)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3532.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 288個 115.00р. ／ iElectronic 在庫表示・数量なし 20 ₽ DIP20 |
| К555АП4 | Rare | 海外 | [Kozak 2140Ю.20-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555AP4_50270t.html)・[Митино С-10 #100023033](https://s-10mitino.ru/s-10/position/?pos=100023033)・[Элемент](https://element-chel.ru/catalog/group871/product32787)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3533.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 8個 70 RUB ／ iElectronic 在庫表示・数量なし 20 ₽ DIP20 |
| К555АП5 | Rare | 海外 | [Kozak 2140Ю.20-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555AP5_50271t.html)・[Митино С-10 #100023034](https://s-10mitino.ru/s-10/position/?pos=100023034)・[Элемент](https://element-chel.ru/catalog/group871/product32789)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3534.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 2個 70 RUB ／ iElectronic 在庫表示・数量なし 20 ₽ DIP20 |
| К555АП6 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) | 端子数の記載が不一致 |
| К555АП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555АП8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555АП9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555АП10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555АП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555АП13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ВЖ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ГГ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИВ1 | Rare | 海外 | [Bereka 13455](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、37個・10.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ИВ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИВ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИД3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИД4 | Rare | 海外 | [Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555ID4_50273t.html)・[Митино С-10 #100023037](https://s-10mitino.ru/s-10/position/?pos=100023037)・[Элемент](https://element-chel.ru/catalog/group871/product32797)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3540.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 1個 70 RUB ／ iElectronic 在庫表示・数量なし 20 ₽ DIP16 |
| К555ИД5 | Rare | 海外 | [Bereka 13459](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、39個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023038)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ИД6 | Rare | 海外 | [Kozak 201.16-5](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555ID6_50274t.html)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3542.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 5個 70 RUB ／ iElectronic 在庫表示・数量なし 20 ₽ DIP16 |
| К555ИД7А | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИД10 | Rare | 海外 | [Bereka 13456](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、24個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023040)・[Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ИД10В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИД18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИЕ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИЕ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИЕ12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИЕ13 | Rare | 海外 | [Bereka 13462](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、11個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023047)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ИЕ14 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555IE14_50282t.html)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3553.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 4個 70 RUB ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| К555ИЕ15 | Rare | 海外 | [Bereka 13464](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、12個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023048)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ИЕ17 | Rare | 海外 | [Bereka 13467](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、26個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023049)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ИЕ18 | Rare | 海外 | [Kozak 201.16-16](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555IE18_50276t.html)・[Митино С-10 #100023050](https://s-10mitino.ru/s-10/position/?pos=100023050)・[Элемент](https://element-chel.ru/catalog/group871/product37915)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3556.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 2個 70 RUB ／ iElectronic 在庫表示・数量なし 25 ₽ DIP16 |
| К555ИЕ19 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555IE19_50284t.html)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3557.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 1個 70 RUB ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| К555ИЕ20 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИЕ21 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИМ5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИМ6 | 未判定 | 保留 | [Метр](https://www.metr-sm.ru/microsxotech/) | 外形または価格を未確認 |
| К555ИМ7 | Rare | 海外 | [Kozak 239.24-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[ECWorld 1995-05-31 МИОН dip](https://ecworld.ru/support/ssf/K555.htm)・[РадиоИзба](https://info.radioizba.ru/cat/product_id-7345.09/) | 12/31　РадиоИзба 41個・54 ₽の専門流通。旧資料のDIP欄と照合。 |
| К555ИП3 | Rare | 海外 | [Kozak 239.24-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Митино С-10 #100023052](https://s-10mitino.ru/s-10/position/?pos=100023052)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3561.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 16個 115.00р. ／ iElectronic 在庫表示・数量なし 20 ₽ DIP24 |
| К555ИП4 | Rare | 海外 | [Bereka 13479](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、5個・10.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ИП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИП6 | Rare | 海外 | [Bereka 13481](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、6個・10.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ИП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИП8 | Rare | 海外 | [Bereka 6434](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、356個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023055)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ИП9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР8 | Rare | 海外 | [dalkon.ru](https://dalkon.ru/tovary-bez-kategorii/mikroshemy-otechestvennye/mikroshema-k555ir8/)・[Kozak 201.14-8](https://www.inp.nsk.su/~kozak/adv/advh15.htm) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。dalkon.ru 12個 DIP-14 ／ 外形表は14端子 |
| К555ИР9 | Rare | 海外 | [dalkon.ru](https://dalkon.ru/tovary-bez-kategorii/mikroshemy-otechestvennye/mikroshema-k555ir9/)・[Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh15.htm) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。dalkon.ru 6個 DIP-16 ／ 外形表は16端子 |
| К555ИР9В | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023057) | 外形または価格を未確認 |
| К555ИР10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР10В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР11А | SuperRare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Мешок（検索抜粋）](https://meshok.net/item/346504278_%D0%9C%D0%B8%D0%BA%D1%80%D0%BE%D1%81%D1%85%D0%B5%D0%BC%D0%B0_%D0%9A555%D0%98%D0%A011%D0%90)・[SkyLots（検索抜粋）](https://skylots.net/6595708456/Mikroshema%2BK555ir11a%2BNovye) | 12/31　収集家向けМешок 8個・25 ₽、SkyLots 1個単位の9ロット表示。末尾Аまで一致。専門店の対照表や末尾なしは販売に含めず、確認できた小口が個人出品に限られる。 |
| К555ИР15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР16 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555IR16_50285t.html)・[Митино С-10 #100023060](https://s-10mitino.ru/s-10/position/?pos=100023060)・[Элемент](https://element-chel.ru/catalog/group871/product32819)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3571.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 1個 70 RUB ／ iElectronic 在庫表示・数量なし 20 ₽ DIP14 |
| К555ИР24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР25 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР26 | Rare | 海外 | [Kozak 2103.16-2](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555IR26_50288t.html)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3574.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 2個 70 RUB ／ iElectronic 在庫表示・数量なし 20 ₽ DIP16 |
| К555ИР26В | Rare | 海外 | [Bereka 13490](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、76個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023063) |
| К555ИР27 | Rare | 海外 | [Kozak 2140Ю.20-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Митино С-10 #100023064](https://s-10mitino.ru/s-10/position/?pos=100023064)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3575.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 86個 115.00р. ／ iElectronic 在庫表示・数量なし 20 ₽ DIP20 |
| К555ИР28 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР29 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР30 | Rare | 海外 | [Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Митино С-10 #100023065](https://s-10mitino.ru/s-10/position/?pos=100023065)・[Элемент](https://element-chel.ru/catalog/group871/product32827)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3576.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 95個 115.00р. ／ iElectronic 在庫表示・数量なし 20 ₽ DIP16 |
| К555ИР32 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР33 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР34 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР35 | Rare | 海外 | [Kozak 2140Ю.20-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Митино С-10 #100023066](https://s-10mitino.ru/s-10/position/?pos=100023066)・[Элемент](https://element-chel.ru/catalog/group871/product32828)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3578.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 72個 115.00р. ／ iElectronic 在庫表示・数量なし 20 ₽ DIP20 |
| К555ИР38 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ИР43 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[ECWorld 1995-05-31 АЗОН dip](https://ecworld.ru/support/ssf/K555.htm)・[Triema](https://triema.su/shop/products/view/17144981) | 12/31　Triema 100個・128 ₽の専門流通。旧資料のDIP欄と照合。 |
| К555КП11 | Rare | 海外 | [Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555KP11_50290t.html)・[Митино С-10 #100023069](https://s-10mitino.ru/s-10/position/?pos=100023069)・[Элемент](https://element-chel.ru/catalog/group871/product32832)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3581.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 2個 70 RUB ／ iElectronic 在庫表示・数量なし 20 ₽ DIP16 |
| К555КП11А | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555КП11Б | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555КП12 | Rare | 海外 | [Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555KP12_50291t.html)・[Митино С-10 #100023070](https://s-10mitino.ru/s-10/position/?pos=100023070)・[Элемент](https://element-chel.ru/catalog/group871/product32834)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3582.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 21個 70 RUB ／ iElectronic 在庫表示・数量なし 20 ₽ DIP16 |
| К555КП13 | Rare | 海外 | [Bereka 13499](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、162個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023071)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555КП14 | Rare | 海外 | [Bereka 13500](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、289個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023072)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555КП14А | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555КП15 | Rare | 海外 | [Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555KP15_50292t.html)・[Митино С-10 #100023073](https://s-10mitino.ru/s-10/position/?pos=100023073)・[Элемент](https://element-chel.ru/catalog/group871/product32838)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3585.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 17個 70 RUB ／ iElectronic 在庫表示・数量なし 20 ₽ DIP16 |
| К555КП16 | Rare | 海外 | [Bereka 13502](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、349個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023074)・[Kemradio](https://kemradio.ru/K555KP16_50293t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555КП20 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ЛА6 | Rare | 海外 | [Bereka 13514](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、2個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023079)・[Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ЛА10 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Митино С-10 #100023082](https://s-10mitino.ru/s-10/position/?pos=100023082)・[Элемент](https://element-chel.ru/catalog/group871/product32846)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3594.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 86個 115.00р. ／ iElectronic 在庫表示・数量なし 20 ₽ DIP14 |
| К555ЛА11 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Митино С-10 #100023083](https://s-10mitino.ru/s-10/position/?pos=100023083)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3595.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 3個 115.00р. ／ iElectronic 在庫表示・数量なし 20 ₽ DIP14 |
| К555ЛА12 | Rare | 海外 | [Bereka 13509](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、74個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023084)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ЛА12В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ЛА13 | Rare | 海外 | [Bereka 5462](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、19個・8.00 UAH | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/K555LA13_50300t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ЛА13В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ЛЕ4 | Rare | 海外 | [Bereka 13517](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、67個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023086)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ЛЕ4В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ЛИ2 | Rare | 海外 | [Bereka 13519](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、6個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023088)・[Kemradio](https://kemradio.ru/K555LI2_50302t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ЛИ3 | Rare | 海外 | [Bereka 13520](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、338個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023089)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ЛИ3В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ЛИ4 | Rare | 海外 | [Bereka 13521](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、11個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023091)・[Kemradio](https://kemradio.ru/K555LI4_50303t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ЛИ6 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555LI6_50304t.html)・[Митино С-10 #100023092](https://s-10mitino.ru/s-10/position/?pos=100023092)・[Элемент](https://element-chel.ru/catalog/group871/product32884)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3604.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 9個 70 RUB ／ iElectronic 在庫表示・数量なし 20 ₽ DIP14 |
| К555ЛН2 | Rare | 海外 | [Bereka 13525](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、606個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023096)・[Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ЛН2В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ЛП5В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ЛП12 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Митино С-10 #100023100](https://s-10mitino.ru/s-10/position/?pos=100023100)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3611.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 166個 115.00р. ／ iElectronic 在庫表示・数量なし 20 ₽ DIP14 |
| К555ЛП13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ЛП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ЛР4 | Rare | 海外 | [Bereka 13531](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、76個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023101)・[Kemradio](https://kemradio.ru/K555LR4_50309t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ЛР11 | Rare | 海外 | [Bereka 13529](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、184個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023102)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/K555LR11_50308t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ЛР13 | Rare | 海外 | [Bereka 13530](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、26個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023103)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ПЦ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555РУ12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555СП1 | Rare | 海外 | [Bereka 13533](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、907個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023105)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ТВ6 | Rare | 海外 | [Bereka 13535](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、235個・9.00 UAH | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/K555TV6_50310t.html)・[Kemradio](https://kemradio.ru/K555TV6_50311t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К555ТЛ2В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ТМ2В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ТМ7 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) | 端子数の記載が不一致 |
| К555ТМ8 | Rare | 海外 | [Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Митино С-10 #100023110](https://s-10mitino.ru/s-10/position/?pos=100023110)・[Элемент](https://element-chel.ru/catalog/group871/product32916)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3622.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 350個 115.00р. ／ iElectronic 在庫表示・数量なし 20 ₽ DIP16 |
| К555ТМ8В | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ТМ9 | Rare | 海外 | [Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh15.htm)・[Kemradio](https://kemradio.ru/K555TM9_50314t.html)・[Митино С-10 #100023111](https://s-10mitino.ru/s-10/position/?pos=100023111)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3623.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 12個 70 RUB ／ iElectronic 在庫表示・数量なし 20 ₽ DIP16 |
| К555ТМ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К555ТР2 | Rare | 海外 | [Bereka 13544](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、100個・8.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh15.htm) |
| К561ИД1 | Rare | 海外 | [Митино С-10 100036538](https://s-10mitino.ru/s-10/position/?pos=100036538) DIP-16、184個・115.00р. | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023132)・[Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh20.htm) |
| К561ИЕ8 | Rare | 海外 | [Bereka 13373](https://bereka-radio.com.ua/index.php?path=12000_12026&route=product%2Fcategory) DIP-16、137個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023136)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/K561IE8_50319t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh20.htm) |
| К561ИЕ9 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh20.htm)・[Kemradio](https://kemradio.ru/K561IE9_50320t.html)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3663.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 1個 70 RUB ／ iElectronic 在庫表示・数量なし 80 ₽ DIP16 |
| К561ИЕ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К561ИЕ16 | Rare | 海外 | [Bereka 13371](https://bereka-radio.com.ua/index.php?path=12000_12026&route=product%2Fcategory) DIP-16、32個・6.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023143)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/K561IE16_50322t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh20.htm) |
| К561ИР2 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh20.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_561/k561ir2_dip16_mikroskhema_1992g/)・[Kemradio](https://kemradio.ru/K561IR2_50324t.html)・[Митино С-10 #100023148](https://s-10mitino.ru/s-10/position/?pos=100023148)・[Элемент](https://element-chel.ru/catalog/group871/product33001)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3675.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 65個 36 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 80 ₽ DIP16 |
| К561КП1 | Rare | 海外 | [Bereka 13386](https://bereka-radio.com.ua/index.php?path=12000_12026&route=product%2Fcategory) DIP-16、169個・4.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100029507)・[Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023152)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/K561KP1_50325t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh20.htm) |
| К561КП2 | Rare | 海外 | [Bereka 13389](https://bereka-radio.com.ua/index.php?path=12000_12026&route=product%2Fcategory) DIP-16、470個・3.50 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023153)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/K561KP2_50326t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh20.htm) |
| К561КТ3 | Rare | 海外 | [Bereka 6683](https://bereka-radio.com.ua/index.php?path=12000_12026&route=product%2Fcategory) DIP-14、267個・5.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023155)・[Kemradio](https://kemradio.ru/K561KT3_50327t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh20.htm) |
| К561ЛЕ6 | Rare | 海外 | [Bereka 13398](https://bereka-radio.com.ua/index.php?path=12000_12026&route=product%2Fcategory) DIP-14、1408個・4.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh20.htm) |
| К561ЛН2 | Rare | 海外 | [Bereka 13401](https://bereka-radio.com.ua/index.php?path=12000_12026&route=product%2Fcategory) DIP-14、34個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023168)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/K561LN2_50333t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh20.htm) |
| К561ПУ4 | Rare | 海外 | [Bereka 13409](https://bereka-radio.com.ua/index.php?path=12000_12026&route=product%2Fcategory) DIP-16、597個・4.20 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023175)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh20.htm) |
| К589АП16 | Rare | 海外 | [Bereka 2604](https://bereka-radio.com.ua/index.php?path=12000_12031&route=product%2Fcategory) DIP-16、202個・5.00 UAH | 海外専門店で販売。照合先 [外形資料](https://tec.org.ru/board/k589ap16/104-1-0-4986) |
| К589ИК14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| К589ИР12 | Rare | 海外 | [Радиодетали Пермь #33276](https://radiodetali.perm.ru/general/page_elem.php?id=33276&gr=1&kID=90)・[Элемент](https://element-chel.ru/catalog/group871/product33305)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3874.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Радиодетали Пермь 39個 120,00 ₽ ／ iElectronic 在庫表示・数量なし 50 ₽ DIP24 |
| КА561ИЕ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ155ИД1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ155ИЕ4 | Rare | 海外 | [Bereka 7742](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory) DIP-14、31個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022418) |
| КМ155ИЕ8 | Rare | 海外 | [Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_155/km155ie8_dip16_mikroskhema/)・[Митино С-10 #100022424](https://s-10mitino.ru/s-10/position/?pos=100022424)・[Радиодетали Пермь #53159](https://radiodetali.perm.ru/general/page_elem.php?id=53159&gr=1&kID=90)・[Элемент](https://element-chel.ru/catalog/group871/product29921) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 20個 36 ₽ DIP16 |
| КМ155ИП2 | Rare | 海外 | [Bereka #7749](https://bereka-radio.com.ua/index.php?path=12000_12024&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_155/km155ip2_mikroskhema/)・[Радиодетали Пермь #451](https://radiodetali.perm.ru/general/page_elem.php?id=451&gr=1&kID=90)・[Элемент](https://element-chel.ru/catalog/group871/product29937) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 72個 8.00 UAH DIP-14 |
| КМ155ЛА6 | Rare | 海外 | [Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_155/km155la6_dip14_mikroskhema/)・[Радиодетали Пермь #37240](https://radiodetali.perm.ru/general/page_elem.php?id=37240&gr=1&kID=90)・[Элемент](https://element-chel.ru/catalog/group871/product30055) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 74個 32.8 ₽ DIP14 |
| КМ155ЛЕ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ155ЛП9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ155ТВ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555АГ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555АГ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ИВ1 | Rare | 海外 | [Bereka 13545](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、141個・5.00 UAH | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/KM555IV1-shifrator_50272t.html) |
| КМ555ИД6 | Rare | 海外 | [Bereka #13582](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory)・[二次資料](https://gatchina.pw/datasheets/%D0%BC%D0%B8%D0%BA%D1%80%D0%BE%D1%81%D1%85%D0%B5%D0%BC%D1%8B/555/555%D0%98%D0%946.pdf#page=1) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。Bereka 9個 DIP-16 ／ 二次資料は 238.16-2・2103.16-2（16端子、版とメーカーは未確定） |
| КМ555ИД10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ИД18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ИЕ9 | Rare | 海外 | [Bereka 13582](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-16、6個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023045) |
| КМ555ИЕ10 | Rare | 海外 | [dalkon.ru](https://dalkon.ru/tovary-bez-kategorii/mikroshemy-otechestvennye/mikroshema-km555ie10/)・[tec.org.ru](https://tec.org.ru/board/is_standartnoj_logiki_k155_k555_k531/k555ie10/307-1-0-5357) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。dalkon.ru 7個 DIP-16 ／ tec.org.ru は DIP-16・CDIP-16 の表記 |
| КМ555ИЕ17 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ИЕ19 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ИП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ИП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ИР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ИР10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ИР11А | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023058) | 外形または価格を未確認 |
| КМ555ИР15 | Rare | 海外 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023059)・[二次資料](https://storage.ua.prom.st/1510499_k555ir15.pdf#page=1) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。Митино С-10 117個 CDIP16 ／ 二次資料は 238.16-1・201.16-4・2103.16-6（16端子） |
| КМ555ИР26 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ИР32 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555КП20 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ЛА1 | Rare | 海外 | [Митино С-10 #100034322](https://s-10mitino.ru/s-10/position/?pos=100034322)・[Элемент](https://element-chel.ru/catalog/group871/product32845) | 12/31　価格・個数・DIP表示を同一店舗で照合。Митино С-10 92個 115.00р. DIP-14 |
| КМ555ЛА2 | Rare | 海外 | [Bereka #13586](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory)・[Элемент](https://element-chel.ru/catalog/group871/product32854) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 103個 8.00 UAH DIP-14 |
| КМ555ЛА3 | Rare | 海外 | [Bereka 13587](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory) DIP-14、137個・8.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100030880) |
| КМ555ЛА9 | Rare | 海外 | [Bereka #13588](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory)・[Элемент](https://element-chel.ru/catalog/group871/product32863) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 195個 8.00 UAH DIP-14 |
| КМ555ЛА11 | Rare | 海外 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100033020)・[二次資料](https://storage.ua.prom.st/1508676_k555la11.pdf#page=1) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。Митино С-10 100個 CDIP14 ／ 二次資料は 201.14-1・201.14-8・2102.14-2（14端子。端子の説明文に誤記があり、図と外形の記載だけを採用） |
| КМ555ЛА12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ЛА13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ЛЕ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ЛИ1 | Rare | 海外 | [dalkon.ru](https://dalkon.ru/tovary-bez-kategorii/mikroshemy-otechestvennye/mikroshema-km555li1/)・[tec.org.ru](https://tec.org.ru/board/is_standartnoj_logiki_k155_k555_k531/km555li1/307-1-0-5185) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。dalkon.ru 15個 DIP-14 ／ tec.org.ru は DIP-14 の表記 |
| КМ555ЛИ3 | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023090) | 外形または価格を未確認 |
| КМ555ЛИ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ЛИ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ЛН1 | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023094) | 外形または価格を未確認 |
| КМ555ЛН2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ЛП5 | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100023098) | 外形または価格を未確認 |
| КМ555ЛП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ЛР13 | Rare | 海外 | [Bereka #13512](https://bereka-radio.com.ua/index.php?path=12000_12025&route=product%2Fcategory)・[二次資料](https://storage.ua.prom.st/1510295_k555lr13.pdf#page=1) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。Bereka 70個 DIP-14 ／ 二次資料は 201.14-1・201.14-8・2102.14-2（14端子） |
| КМ555ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ТМ2 | Rare | 海外 | [dalkon.ru](https://dalkon.ru/tovary-bez-kategorii/mikroshemy-otechestvennye/mikroshema-km555tm2/)・[Орион](https://orion43.ru/4280-mikroshema-km555tm2-cdip-14-sn74ls74) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。dalkon.ru 2個 DIP-14 ／ Орион は CDIP-14 の表記だけを採用 |
| КМ555ТМ8 | Rare | 海外 | [dalkon.ru](https://dalkon.ru/tovary-bez-kategorii/mikroshemy-otechestvennye/mikroshema-km555tm8/)・[Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh15.htm) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。dalkon.ru 11個 DIP-16 ／ 外形表は К555ТМ8 の行で16端子 |
| КМ555ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ555ТР2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КМ589АП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КН533ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КН533ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КН533ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531АП3 | Rare | 海外 | [Kozak 2140Ю.20-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Митино С-10 #100022951](https://s-10mitino.ru/s-10/position/?pos=100022951)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3361.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 37個 115.00р. ／ iElectronic 在庫表示・数量なし 25 ₽ DIP20 |
| КР531АП4 | Rare | 海外 | [Bereka 77302](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-20、15個・10.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ВА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ВГ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ВС1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ГГ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ИД7 | Rare | 海外 | [Kozak 201.16-16](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Митино С-10 #100022953](https://s-10mitino.ru/s-10/position/?pos=100022953)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3366.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 107個 115.00р. ／ iElectronic 在庫表示・数量なし 25 ₽ DIP16 |
| КР531ИД14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ИЕ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ИЕ14 | Rare | 海外 | [Kozak 201.14-13](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Элемент](https://element-chel.ru/catalog/group871/product31049)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3368.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 1個 30,00 ₽ ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| КР531ИЕ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ИЕ16 | Rare | 海外 | [Kozak 201.16-16](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531ie16_dip16_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product38902)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3369.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 16個 54.4 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP16 |
| КР531ИЕ17 | Rare | 海外 | [Kozak 201.16-16](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531ie17_dip16_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product32627)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3370.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 6個 54.4 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP16 |
| КР531ИЕ18 | Rare | 海外 | [Bereka 77304](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-16、73個・10.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ИК2 | Rare | 海外 | [Kozak 239.24-7](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531ik2_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3373.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Ай-Пи Электрон 35個 68.52 ₽ ／ iElectronic 在庫表示・数量なし 25 ₽ DIP24 |
| КР531ИП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ИП4 | Rare | 海外 | [Bereka 77306](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-16、14個・5.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022957)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ИП5 | Rare | 海外 | [Bereka 77307](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-14、11個・5.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ИР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ИР12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ИР22 | Rare | 海外 | [Kozak 2140Ю.20-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Элемент](https://element-chel.ru/catalog/group871/product32631)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/24318.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 33個 15,00 ₽ ／ iElectronic 在庫表示・数量なし 25 ₽ DIP20 |
| КР531ИР23 | Rare | 海外 | [Kozak 2140Ю.20-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Элемент](https://element-chel.ru/catalog/group871/product32632)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3384.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 11個 15,00 ₽ ／ iElectronic 在庫表示・数量なし 25 ₽ DIP20 |
| КР531ИР24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531КП2 | Rare | 海外 | [Kozak 201.16-16](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531kp2_dip16_mikroskhema/)・[Kemradio](https://kemradio.ru/KR531KP2_50243t.html)・[Митино С-10 #100022961](https://s-10mitino.ru/s-10/position/?pos=100022961)・[Элемент](https://element-chel.ru/catalog/group871/product32638)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3386.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 241個 50.4 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP16 |
| КР531КП7 | Rare | 海外 | [Kozak 201.16-16](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531kp7_dip16_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3387.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 100個 50.4 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP16 |
| КР531КП11 | Rare | 海外 | [Kozak 201.16-16](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531kp11_dip16_mikroskhema/)・[Митино С-10 #100022963](https://s-10mitino.ru/s-10/position/?pos=100022963)・[Элемент](https://element-chel.ru/catalog/group871/product32633)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3388.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 204個 50.4 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP16 |
| КР531КП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531КП14 | Rare | 海外 | [Bereka 77314](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-16、64個・5.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022964)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531КП15 | Rare | 海外 | [Kozak 201.16-12](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Элемент](https://element-chel.ru/catalog/group871/product32636)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3391.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 1個 15,00 ₽ ／ iElectronic 在庫表示・数量なし 25 ₽ DIP16 |
| КР531КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531КП18 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) | 端子数の記載が不一致 |
| КР531ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ЛА2 | Rare | 海外 | [Bereka 99106](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-14、238個・5.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022966)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ЛА3 | Rare | 海外 | [Bereka 99107](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-14、233個・5.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022967)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ЛА4 | Rare | 海外 | [Bereka 99109](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-14、61個・5.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022968)・[Kemradio](https://kemradio.ru/KR531LA4_50245t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ЛА9 | Rare | 海外 | [Bereka 15852](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-14、34個・5.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022969)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ЛА12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ЛА13 | Rare | 海外 | [Митино С-10 100022970](https://s-10mitino.ru/s-10/position/?pos=100022970) DIP-14、2個・115.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ЛА19 | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022972) | 外形または価格を未確認 |
| КР531ЛЕ1 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Митино С-10 #100022973](https://s-10mitino.ru/s-10/position/?pos=100022973)・[Элемент](https://element-chel.ru/catalog/group871/product32645)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3401.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 40個 115.00р. ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| КР531ЛЕ7 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Митино С-10 #100022974](https://s-10mitino.ru/s-10/position/?pos=100022974)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3402.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 121個 115.00р. ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| КР531ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ЛИ3 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531li3_dip14_mikroskhema/)・[Kemradio](https://kemradio.ru/KR531LI3_50246t.html)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3404.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 47個 54.4 ₽ DIP14 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| КР531ЛЛ1 | Rare | 海外 | [Bereka 77322](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-14、18個・4.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ЛН1 | Rare | 海外 | [Bereka 97550](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-14、251個・4.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100036640)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ЛН2 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Митино С-10 #100022978](https://s-10mitino.ru/s-10/position/?pos=100022978)・[Элемент](https://element-chel.ru/catalog/group871/product32654)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3406.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 19個 115.00р. ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| КР531ЛП5 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531lp5_dip14_mikroskhema_/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3407.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 115個 50.4 ₽ DIP14 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| КР531ЛР9 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531lr9_dip14_mikroskhema_1/)・[Митино С-10 #100022979](https://s-10mitino.ru/s-10/position/?pos=100022979)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3410.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 10個 54.4 ₽ DIP14 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| КР531ЛР10 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Элемент](https://element-chel.ru/catalog/group871/product32655)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3408.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 20個 15,00 ₽ ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| КР531ЛР11 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531lr11_dip14_mikroskhema_1/)・[Митино С-10 #100022980](https://s-10mitino.ru/s-10/position/?pos=100022980)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3409.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 89個 45.6 ₽ DIP14 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| КР531РУ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531РУ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531РУ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531СП1 | Rare | 海外 | [Bereka 77324](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-16、59個・6.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh14.htm) |
| КР531ТВ9 | 未判定 | 保留 | [Bereka](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) | 端子数の記載が不一致 |
| КР531ТВ10 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531tv10_dip14_mikroskhema/) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 95個 50.4 ₽ DIP14 |
| КР531ТВ11 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531tv11_dip14_mikroskhema_1/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3417.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 20個 54.4 ₽ DIP14 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| КР531ТВ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР531ТЛ3 | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022982) | 外形または価格を未確認 |
| КР531ТМ2 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/kr531tm2_dip14_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product32658)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3420.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 2個 57.6 ₽ DIP14 ／ iElectronic 在庫表示・数量なし 25 ₽ DIP14 |
| КР531ТМ8 | 未判定 | 保留 | [Метр](https://www.metr-sm.ru/microsxotech/) | 外形または価格を未確認 |
| КР531ТМ9 | Rare | 海外 | [Kozak 201.16-12](https://www.inp.nsk.su/~kozak/adv/advh14.htm)・[Kemradio](https://kemradio.ru/KR531TM9_50249t.html)・[Митино С-10 #100022983](https://s-10mitino.ru/s-10/position/?pos=100022983)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/3421.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 1個 50 RUB ／ iElectronic 在庫表示・数量なし 25 ₽ DIP16 |
| КР555АГ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР555ИЕ19 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР580ВК28 | Rare | 海外 | [Bereka 14019](https://bereka-radio.com.ua/index.php?path=12000_93558&route=product%2Fcategory) DIP-28、125個・5.00 UAH | 海外専門店で販売。照合先 [外形資料](https://tec.org.ru/board/kr580vk28/104-1-0-4881) |
| КР580ВК38 | Rare | 海外 | [Bereka 14020](https://bereka-radio.com.ua/index.php?path=12000_93558&route=product%2Fcategory) DIP-28、130個・5.00 UAH | 海外専門店で販売。照合先 [外形資料](https://ecworld.ru/support/ssf/K580.htm) |
| КР1530ИП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1530ЛА20 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1530ЛИ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531АП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531АП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИД7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИД14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИД22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИЕ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИЕ18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИМ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИР8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИР22 | Rare | 海外 | [Kozak 2140Ю.20-1](https://www.inp.nsk.su/~kozak/adv/advh18.htm)・[ECWorld 1996-02-08 ГАММА , ЭЛЬКОР dip](https://www.ecworld.ru/support/ssf/K1531.htm)・[Мешок（検索抜粋）](https://meshok.net/item/296254820_%D0%9C%D0%B8%D0%BA%D1%80%D0%BE%D1%81%D1%85%D0%B5%D0%BC%D0%B0_%D0%9A%D0%A01531%D0%98%D0%A022)・[Западприбор 取寄100個超の併記（検索抜粋）](https://zapadpribor.com/kr1531ir22/) | 12/31　Мешок に1個・100 ₽、別にЗападприбор 取寄100個超の併記。業者の数量は実在庫と合算しない。 |
| КР1531ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИР40 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ИР41 | ManiacRare(SSR) | 海外 | [Kozak 2140Ю.20-1](https://www.inp.nsk.su/~kozak/adv/advh18.htm)・[ECWorld 1996-02-08 ЭЛЬКОР dip](https://www.ecworld.ru/support/ssf/K1531.htm)・[Arbatex 関連欄](https://arbatex.ru/catalog/mikroskhemy/mikroskhemy_otechestvennye/3137/) | 12/31　業者の関連品欄に82 ₽ の表示。対象品の購入単位・数量は確認できず。DIPの資料あり。両表記と個人市場も検索し、単品購入は裏付けられない。 |
| КР1531ИР42 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531КП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531КП12 | Rare | 海外 | [Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh18.htm)・[ECWorld 1996-02-08 ГАММА dip](https://www.ecworld.ru/support/ssf/K1531.htm)・[Мешок（検索抜粋）](https://meshok.net/item/287545300_%D0%9A%D0%A01531%D0%9A%D0%9F12_%D0%BC%D0%B8%D0%BA%D1%80%D0%BE%D1%81%D1%85%D0%B5%D0%BC%D0%B0_1991%D0%B3_%D0%9D%D0%BE%D0%B2%D1%8B%D0%B5)・[Arbatex 価格要確認（検索抜粋）](https://arbatex.ru/catalog/mikroskhemy/mikroskhemy_otechestvennye/35713/) | 12/31　Мешок に10個・30 ₽、別にArbatex 価格要確認。業者の数量は実在庫と合算しない。 |
| КР1531КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531КП15 | Rare | 海外 | [Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh18.htm)・[ECWorld 1996-02-08 ГАММА dip](https://www.ecworld.ru/support/ssf/K1531.htm)・[Мешок（検索抜粋）](https://meshok.net/item/359600575_%D0%9A%D0%A01531%D0%9A%D0%9F15_%D0%BC%D0%B8%D0%BA%D1%80%D0%BE%D1%81%D1%85%D0%B5%D0%BC%D0%B0_1990%D0%B3_%D0%9D%D0%BE%D0%B2%D1%8B%D0%B5)・[530 Киловатт 在庫表示（検索抜粋）](https://rele-shop.com/shop/mikroskhemy/mikroskhema-kr1531kp15/) | 12/31　Мешок に7個・60 ₽、別に530 Киловатт 在庫表示。業者の数量は実在庫と合算しない。 |
| КР1531КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531КП18 | Rare | 海外 | [Kozak 201.16-16](https://www.inp.nsk.su/~kozak/adv/advh18.htm)・[ECWorld 1996-02-08 ЭЛЬКОР dip](https://www.ecworld.ru/support/ssf/K1531.htm)・[Мешок（検索抜粋）](https://meshok.net/item/309333798_%D0%9C%D0%B8%D0%BA%D1%80%D0%BE%D1%81%D1%85%D0%B5%D0%BC%D0%B0_%D0%9A%D0%A01531%D0%9A%D0%9F18)・[Западприбор 取寄100個超の併記（検索抜粋）](https://zapadpribor.com/kr1531kp18/) | 12/31　Мешок に5個・40 ₽、別にЗападприбор 取寄100個超の併記。業者の数量は実在庫と合算しない。 |
| КР1531ЛА1 | Rare | 海外 | [Bereka 8478](https://bereka-radio.com.ua/index.php?path=12000_12047&route=product%2Fcategory) DIP-14、27個・10.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh18.htm) |
| КР1531ЛА3 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh18.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1531/kr1531la3_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4261.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Ай-Пи Электрон 5個 51.2 ₽ ／ iElectronic 在庫表示・数量なし 50 ₽ DIP14 |
| КР1531ЛА4 | Rare | 海外 | [Bereka 8480](https://bereka-radio.com.ua/index.php?path=12000_12047&route=product%2Fcategory) DIP-14、28個・10.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh18.htm) |
| КР1531ЛЕ1 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh18.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1531/kr1531le1_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product29617)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4263.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Ай-Пи Электрон 23個 51.2 ₽ ／ iElectronic 在庫表示・数量なし 50 ₽ DIP14 |
| КР1531ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ЛИ3 | Rare | 海外 | [Bereka 8482](https://bereka-radio.com.ua/index.php?path=12000_12047&route=product%2Fcategory) DIP-14、49個・10.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh18.htm) |
| КР1531ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ЛР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531РУ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531СП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ТВ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ТВ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ТВ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ТМ2 | Rare | 海外 | [Митино С-10 100022305](https://s-10mitino.ru/s-10/position/?pos=100022305) DIP-14、13個・115.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh18.htm) |
| КР1531ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1531ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533АГ3 | Rare | 海外 | [Kozak 238.16-2](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Митино С-10 #100033529](https://s-10mitino.ru/s-10/position/?pos=100033529)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4300.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 54個 170.00р. ／ iElectronic 在庫表示・数量なし 50 ₽ DIP16 |
| КР1533АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533АП4 | Rare | 海外 | [Bereka 8494](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-20、1個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022319)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533АП5 | Rare | 海外 | [Kozak 2140.20-8](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533ap5_dip20_mikroskhema_1993g/)・[Элемент](https://element-chel.ru/catalog/group871/product29627)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4303.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 140個 40 ₽ DIP20 ／ iElectronic 在庫表示・数量なし 100 ₽ DIP20 |
| КР1533АП6 | Rare | 海外 | [Kozak 2140.20-8](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Kemradio](https://kemradio.ru/KR1533AP6_50074t.html)・[Элемент](https://element-chel.ru/catalog/group871/product29628)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4304.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 4個 150 RUB ／ iElectronic 在庫表示・数量なし 60 ₽ DIP20 |
| КР1533АП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533АП9 | Rare | 海外 | [Bereka 8497](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-20、26個・10.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533АП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533АП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533АП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533АП17 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ИД3 | Rare | 海外 | [Kozak 2142.24-2](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Kemradio](https://kemradio.ru/KR1533ID3_50079t.html)・[Элемент](https://element-chel.ru/catalog/group871/product29633)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4309.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 3個 150 RUB ／ iElectronic 在庫表示・数量なし 150 ₽ DIP24 |
| КР1533ИД4 | Rare | 海外 | [Митино С-10 100032663](https://s-10mitino.ru/s-10/position/?pos=100032663) DIP-16、95個・115.00р. | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022324)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИД7 | Rare | 海外 | [Митино С-10 100022326](https://s-10mitino.ru/s-10/position/?pos=100022326) DIP-16、83個・170.00р. | 海外専門店で販売。照合先 [Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИД14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ИЕ2 | Rare | 海外 | [Митино С-10 100022327](https://s-10mitino.ru/s-10/position/?pos=100022327) DIP-14、78個・145.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИЕ5 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29651)・[Митино С-10 #100022329](https://s-10mitino.ru/s-10/position/?pos=100022329)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4314.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Элемент 485個 40,00 ₽ DIP-14 ／ iElectronic 在庫表示・数量なし 100 ₽ DIP14 |
| КР1533ИЕ6 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533ie6_dip16_mikroskhema_1991g/)・[Митино С-10 #100022330](https://s-10mitino.ru/s-10/position/?pos=100022330)・[Элемент](https://element-chel.ru/catalog/group871/product29654)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4315.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 146個 40 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 70 ₽ DIP16 |
| КР1533ИЕ7 | Rare | 海外 | [Bereka 8506](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-16、34個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022331)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/KR1533IE7_50077t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИЕ9 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533ie9_dip16_mikroskhema_1992g/)・[Bereka #8507](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory)・[Митино С-10 #100022332](https://s-10mitino.ru/s-10/position/?pos=100022332)・[Элемент](https://element-chel.ru/catalog/group871/product29663)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4317.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 180個 40 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 100 ₽ DIP16 |
| КР1533ИЕ10 | Rare | 海外 | [Bereka 8502](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-16、62個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022333)・[Kemradio](https://kemradio.ru/KR1533IE10_50075t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИЕ11 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533ie11_dip16_mikroskhema/)・[Kemradio](https://kemradio.ru/KR1533IE11_50076t.html)・[Элемент](https://element-chel.ru/catalog/group871/product29641)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4319.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 165個 40 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 80 ₽ DIP16 |
| КР1533ИЕ12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ИЕ13 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29643)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4320.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 69個 78,00 ₽ ／ iElectronic 在庫表示・数量なし 80 ₽ DIP16 |
| КР1533ИЕ18 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533ie18_dip16_mikroskhema/)・[Kemradio](https://kemradio.ru/KR1533IE18_50078t.html)・[Элемент](https://element-chel.ru/catalog/group871/product29645)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4321.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 103個 40 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 100 ₽ DIP16 |
| КР1533ИЕ19 | Rare | 海外 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022334)・[ИНТЕГРАЛ 2026年版カタログ](https://integral.by/upload/iblock/e95/tggexcmdh3zu2zv45x0onrg7ats427y3/Catalog_2026.pdf#page=111) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。Митино С-10 363個 DIP14 ／ メーカーのカタログは 2102Ю.14-В（14端子）。16端子とする外形表は採らない |
| КР1533ИП3 | Rare | 海外 | [Bereka 8508](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-24、15個・22.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИП4 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533ip4_mikroskhema/)・[Элемент](https://element-chel.ru/catalog/group871/product29665)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4324.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Ай-Пи Электрон 49個 68.52 ₽ ／ iElectronic 在庫表示・数量なし 100 ₽ DIP16 |
| КР1533ИП5 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29667)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4325.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 70個 50,00 ₽ ／ iElectronic 在庫表示・数量なし 80 ₽ DIP14 |
| КР1533ИП6 | Rare | 海外 | [Bereka 8509](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-14、27個・12.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИП7 | Rare | 海外 | [Bereka 8510](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-14、3個・15.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИР8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ИР9 | Rare | 海外 | [Митино С-10 100022336](https://s-10mitino.ru/s-10/position/?pos=100022336) DIP-16、213個・170.00р. | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/KR1533IR9_50080t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИР10 | Rare | 海外 | [Митино С-10 100022337](https://s-10mitino.ru/s-10/position/?pos=100022337) DIP-16、90個・115.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИР13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ИР15 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533ir15_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4331.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Ай-Пи Электрон 120個 68.52 ₽ ／ iElectronic 在庫表示・数量なし 150 ₽ DIP16 |
| КР1533ИР16 | Rare | 海外 | [Митино С-10 100022338](https://s-10mitino.ru/s-10/position/?pos=100022338) DIP-14、65個・135.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИР22 | Rare | 海外 | [Митино С-10 100022339](https://s-10mitino.ru/s-10/position/?pos=100022339) DIP-20、9個・135.00р. | 海外専門店で販売。照合先 [Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИР23 | Rare | 海外 | [Митино С-10 100032796](https://s-10mitino.ru/s-10/position/?pos=100032796) DIP-20、46個・170.00р. | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022341)・[Kemradio](https://kemradio.ru/KR1533IR23_50081t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИР24 | Rare | 海外 | [Kozak 2140.20-8](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Kemradio](https://kemradio.ru/KR1533IR24_50082t.html)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4335.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 1個 150 RUB ／ iElectronic 在庫表示・数量なし 80 ₽ DIP20 |
| КР1533ИР26 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Kemradio](https://kemradio.ru/KR1533IR26_50083t.html)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4336.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 1個 150 RUB ／ iElectronic 在庫表示・数量なし 150 ₽ DIP16 |
| КР1533ИР27 | Rare | 海外 | [Митино С-10 100022344](https://s-10mitino.ru/s-10/position/?pos=100022344) DIP-20、141個・115.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИР29 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ИР30 | Rare | 海外 | [Митино С-10 100022346](https://s-10mitino.ru/s-10/position/?pos=100022346) DIP-16、100個・115.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИР32 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ИР33 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ИР34 | 未判定 | 保留 | [Kemradio](https://kemradio.ru/KR1533IR34_50084t.html) | 外形または価格を未確認 |
| КР1533ИР35 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ИР37 | Rare | 海外 | [Митино С-10 100034797](https://s-10mitino.ru/s-10/position/?pos=100034797) DIP-20、3個・280.00р. | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/KR1533IR37_50085t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ИР38 | Rare | 海外 | [Kozak 2142.24-2](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29695)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4343.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 6個 46,00 ₽ ／ iElectronic 在庫表示・数量なし 150 ₽ DIP24 |
| КР1533КП2 | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022351) | 端子数の記載が不一致 |
| КР1533КП7 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29724)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4345.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 312個 42,00 ₽ ／ iElectronic 在庫表示・数量なし 60 ₽ DIP16 |
| КР1533КП11 | 未判定 | 保留 | [Метр](https://www.metr-sm.ru/microsxotech/) | 外形または価格を未確認 |
| КР1533КП11А | Rare | 海外 | [Митино С-10 #100033774](https://s-10mitino.ru/s-10/position/?pos=100033774)・[Элемент](https://element-chel.ru/catalog/group871/product29701) | 12/31　価格・個数・DIP表示を同一店舗で照合。Митино С-10 54個 170.00р. DIP-16 |
| КР1533КП12 | Rare | 海外 | [Митино С-10 100022354](https://s-10mitino.ru/s-10/position/?pos=100022354) DIP-16、459個・170.00р. | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/KR1533KP12_50100t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533КП13 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533kp13_dip16_mikroskhema/)・[Kemradio](https://kemradio.ru/KR1533KP13_50101t.html)・[Митино С-10 #100022355](https://s-10mitino.ru/s-10/position/?pos=100022355)・[Элемент](https://element-chel.ru/catalog/group871/product29707)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4348.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 44個 47.2 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 80 ₽ DIP16 |
| КР1533КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533КП14А | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022356) | 外形または価格を未確認 |
| КР1533КП15 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533kp15_dip16_mikroskhema/)・[Kemradio](https://kemradio.ru/KR1533KP15_50102t.html)・[Митино С-10 #100022357](https://s-10mitino.ru/s-10/position/?pos=100022357)・[Элемент](https://element-chel.ru/catalog/group871/product29715)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4350.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 9個 47.2 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 70 ₽ DIP16 |
| КР1533КП16 | Rare | 海外 | [Bereka 8523](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-16、36個・12.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022358)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533КП18 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533kp18_dip16_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4353.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 20個 47.2 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 100 ₽ DIP16 |
| КР1533ЛА1 | Rare | 海外 | [Bereka 8526](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-14、25個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022359)・[Kemradio](https://kemradio.ru/KR1533LA1_50086t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛА2 | Rare | 海外 | [Bereka 8527](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-14、345個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022360)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛА3 | Rare | 海外 | [Митино С-10 100036947](https://s-10mitino.ru/s-10/position/?pos=100036947) DIP-14、96個・180.00р. | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022361)・[Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛА4 | Rare | 海外 | [Bereka 8530](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-14、438個・10.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022363)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛА6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ЛА8 | Rare | 海外 | [Митино С-10 100022365](https://s-10mitino.ru/s-10/position/?pos=100022365) DIP-14、452個・115.00р. | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/KR1533LA8_50089t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛА9 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533la9_dip14_mikroskhema/)・[Bereka #8532](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory)・[Элемент](https://element-chel.ru/catalog/group871/product29743)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4361.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 94個 40 ₽ DIP14 ／ iElectronic 在庫表示・数量なし 80 ₽ DIP14 |
| КР1533ЛА10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ЛА21 | Rare | 海外 | [raztorg.ru](https://raztorg.ru/magazin/product/kr1533la21)・[ИНТЕГРАЛ 2026年版カタログ](https://integral.by/upload/iblock/e95/tggexcmdh3zu2zv45x0onrg7ats427y3/Catalog_2026.pdf#page=113) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。raztorg.ru 35個 DIP-14 ／ メーカーのカタログは 2102Ю.14-В（14端子） |
| КР1533ЛА22 | Rare | 海外 | [dalkon.ru](https://dalkon.ru/tovary-bez-kategorii/mikroshemy-otechestvennye/mikroshema-kr1533la22/)・[ИНТЕГРАЛ 2026年版カタログ](https://integral.by/upload/iblock/e95/tggexcmdh3zu2zv45x0onrg7ats427y3/Catalog_2026.pdf#page=113) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。dalkon.ru 30個 DIP-14 ／ メーカーのカタログは 2102Ю.14-В（14端子） |
| КР1533ЛА23 | Rare | 海外 | [dalkon.ru](https://dalkon.ru/tovary-bez-kategorii/mikroshemy-otechestvennye/mikroshema-kr1533la23/)・[ИНТЕГРАЛ 2026年版カタログ](https://integral.by/upload/iblock/e95/tggexcmdh3zu2zv45x0onrg7ats427y3/Catalog_2026.pdf#page=113) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。dalkon.ru 3個 DIP-14 ／ メーカーのカタログは 2102Ю.14-В（14端子） |
| КР1533ЛЕ1 | Rare | 海外 | [Митино С-10 100035463](https://s-10mitino.ru/s-10/position/?pos=100035463) DIP-14、22個・170.00р. | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100035462)・[Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100031416)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/KR1533LE1_50090t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛЕ4 | Rare | 海外 | [Митино С-10 100022369](https://s-10mitino.ru/s-10/position/?pos=100022369) DIP-14、138個・170.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ЛИ1 | Rare | 海外 | [Митино С-10 100022370](https://s-10mitino.ru/s-10/position/?pos=100022370) DIP-14、48個・115.00р. | 海外専門店で販売。照合先 [Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/KR1533LI1_50091t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛИ2 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Kemradio](https://kemradio.ru/KR1533LI2_50092t.html)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4371.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 2個 150 RUB ／ iElectronic 在庫表示・数量なし 80 ₽ DIP14 |
| КР1533ЛИ3 | Rare | 海外 | [Митино С-10 100022372](https://s-10mitino.ru/s-10/position/?pos=100022372) DIP-14、45個・115.00р. | 海外専門店で販売。照合先 [Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛИ4 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533li4_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4373.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Ай-Пи Электрон 27個 68.52 ₽ ／ iElectronic 在庫表示・数量なし 80 ₽ DIP14 |
| КР1533ЛИ6 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Митино С-10 #100022373](https://s-10mitino.ru/s-10/position/?pos=100022373)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4374.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 48個 115.00р. ／ iElectronic 在庫表示・数量なし 80 ₽ DIP14 |
| КР1533ЛЛ1 | Rare | 海外 | [Митино С-10 100022375](https://s-10mitino.ru/s-10/position/?pos=100022375) DIP-14、14個・160.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛЛ4 | Rare | 海外 | [Митино С-10 100022376](https://s-10mitino.ru/s-10/position/?pos=100022376) DIP-14、25個・115.00р. | 海外専門店で販売。照合先 [Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛН1 | Rare | 海外 | [Митино С-10 100022377](https://s-10mitino.ru/s-10/position/?pos=100022377) DIP-14、9個・170.00р. | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100035141)・[Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100035140)・[Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/KR1533LN1_50093t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛН2 | Rare | 海外 | [Митино С-10 100022378](https://s-10mitino.ru/s-10/position/?pos=100022378) DIP-14、464個・115.00р. | 海外専門店で販売。照合先 [Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/KR1533LN2_50094t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛН7 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Митино С-10 #100022379](https://s-10mitino.ru/s-10/position/?pos=100022379)・[Элемент](https://element-chel.ru/catalog/group871/product29773)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4381.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Митино С-10 20個 115.00р. ／ iElectronic 在庫表示・数量なし 100 ₽ DIP16 |
| КР1533ЛН8 | Rare | 海外 | [Митино С-10 100037428](https://s-10mitino.ru/s-10/position/?pos=100037428) DIP-14、100個・115.00р. | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022380)・[Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ЛП5 | Rare | 海外 | [Bereka 8548](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-14、456個・12.00 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022384)・[Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛП8 | Rare | 海外 | [Митино С-10 #100036578](https://s-10mitino.ru/s-10/position/?pos=100036578)・[Элемент](https://element-chel.ru/catalog/group871/product29777)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4386.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Митино С-10 36個 200.00р. DIP-14 ／ iElectronic 在庫表示・数量なし 150 ₽ DIP14 |
| КР1533ЛП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ЛР4 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Kemradio](https://kemradio.ru/KR1533LR4_50097t.html)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533lr4_mikroskhema/)・[Митино С-10 #100022387](https://s-10mitino.ru/s-10/position/?pos=100022387)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4390.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 6個 150 RUB ／ iElectronic 在庫表示・数量なし 70 ₽ DIP14 |
| КР1533ЛР11 | Rare | 海外 | [Митино С-10 100022388](https://s-10mitino.ru/s-10/position/?pos=100022388) DIP-14、352個・115.00р. | 海外専門店で販売。照合先 [Kemradio](https://kemradio.ru/KR1533LR11_50095t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ЛР13 | Rare | 海外 | [Kozak 201.14-2](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Bereka #8551](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory)・[Kemradio](https://kemradio.ru/KR1533LR13_50096t.html)・[Митино С-10 #100022389](https://s-10mitino.ru/s-10/position/?pos=100022389)・[Элемент](https://element-chel.ru/catalog/group871/product29779)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4392.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Bereka 28個 10.00 UAH ／ iElectronic 在庫表示・数量なし 60 ₽ DIP14 |
| КР1533СП1 | Rare | 海外 | [Bereka 8552](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-16、47個・10.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ТВ6 | Rare | 海外 | [Kozak 201.14-6](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29784)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4394.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 34個 30,00 ₽ ／ iElectronic 在庫表示・数量なし 60 ₽ DIP14 |
| КР1533ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ТВ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ТВ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1533ТВ15 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533tv15_dip16_mikroskhema/)・[Bereka #8554](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory)・[Kemradio](https://kemradio.ru/KR1533TV15_50103t.html)・[Митино С-10 #100022390](https://s-10mitino.ru/s-10/position/?pos=100022390)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4397.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 102個 40 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 100 ₽ DIP16 |
| КР1533ТЛ2 | Rare | 海外 | [Митино С-10 100022391](https://s-10mitino.ru/s-10/position/?pos=100022391) DIP-14、70個・135.00р. | 海外専門店で販売。照合先 [Метр](https://www.metr-sm.ru/microsxotech/)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ТМ2 | Rare | 海外 | [Митино С-10 100022392](https://s-10mitino.ru/s-10/position/?pos=100022392) DIP-14、3829個・115.00р. | 海外専門店で販売。照合先 [Метр](https://www.metr-sm.ru/microsxotech/)・[Kemradio](https://kemradio.ru/KR1533TM2_50104t.html)・[外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ТМ7 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Kemradio](https://kemradio.ru/KR1533TM7_50105t.html)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4401.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Kemradio 2個 150 RUB ／ iElectronic 在庫表示・数量なし 100 ₽ DIP16 |
| КР1533ТМ8 | Rare | 海外 | [Митино С-10 100022393](https://s-10mitino.ru/s-10/position/?pos=100022393) DIP-16、482個・115.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1533ТМ9 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh19.htm)・[Ай-Пи Электрон](https://www.ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1533/kr1533tm9_dip16_mikroskhema/)・[Kemradio](https://kemradio.ru/KR1533TM9_50106t.html)・[Митино С-10 #100022394](https://s-10mitino.ru/s-10/position/?pos=100022394)・[Элемент](https://element-chel.ru/catalog/group871/product29795)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4403.html)・[Метр](https://www.metr-sm.ru/microsxotech/) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 115個 40 ₽ DIP16 ／ iElectronic 在庫表示・数量なし 65 ₽ DIP16 |
| КР1533ТР2 | Rare | 海外 | [Bereka 8558](https://bereka-radio.com.ua/index.php?path=12000_12013&route=product%2Fcategory) DIP-16、26個・10.00 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh19.htm) |
| КР1554АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554АП4 | Rare | 海外 | [Kozak 2140.20-8](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29820)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4411.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 16個 75,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP20 |
| КР1554АП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554АП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554АП9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554АП24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554АП25 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554АП26 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИД7 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29887)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4419.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 2個 66,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP16 |
| КР1554ИД14 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29449)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4420.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 1個 42,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP16 |
| КР1554ИЕ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИЕ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИЕ10 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29850)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4424.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 9個 44,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP16 |
| КР1554ИЕ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИЕ16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИЕ17 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИЕ18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИМ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИР8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИР10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИР22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИР23 | Rare | 海外 | [Kozak 2140.20-8](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29821)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4432.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 11個 54,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP20 |
| КР1554ИР24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИР29 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИР33 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИР35 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИР37 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ИР40 | Rare | 海外 | [Kozak 2140.20-8](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29825)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4436.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 5個 60,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP20 |
| КР1554ИР41 | Rare | 海外 | [Kozak 2140.20-8](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29826)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4437.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 10個 30,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP20 |
| КР1554ИР46 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554КП2 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1554/kr1554kp2_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4441.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Ай-Пи Электрон 23個 68.52 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP16 |
| КР1554КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554КП11 | Rare | 海外 | [Kozak 2103.16-8](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29832)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4443.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 10個 33,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP16 |
| КР1554КП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ЛА1 | Rare | 海外 | [Kozak 2102.14-1](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29835)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4449.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 13個 30,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP14 |
| КР1554ЛА3 | Rare | 海外 | [Kozak 2102.14-1](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29837)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4450.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 204個 42,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP14 |
| КР1554ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ЛЕ1 | Rare | 海外 | [dalkon.ru](https://dalkon.ru/tovary-bez-kategorii/mikroshemy-otechestvennye/mikroshema-kr1554le1/)・[Kozak 2102.14-1](https://www.inp.nsk.su/~kozak/adv/advh23.htm) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。dalkon.ru 17個 DIP-14 ／ 外形表は14端子 |
| КР1554ЛЕ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ЛИ1 | Rare | 海外 | [dalkon.ru](https://dalkon.ru/tovary-bez-kategorii/mikroshemy-otechestvennye/mikroshema-kr1554li1/)・[Kozak 2102.14-1](https://www.inp.nsk.su/~kozak/adv/advh23.htm) | 1/1　原綴り・数量・DIP表示を販売ページで再照合。dalkon.ru 18個 DIP-14 ／ 外形表は14端子 |
| КР1554ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ЛИ5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ЛИ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ЛИ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ЛЛ1 | Rare | 海外 | [Kozak 2102.14-1](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29845)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4458.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 1個 33,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP14 |
| КР1554ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ЛП5 | Rare | 海外 | [Kozak 2102.14-1](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29951)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4460.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 1個 33,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP14 |
| КР1554ЛП8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554СП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ТВ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ТЛ2 | Rare | 海外 | [Kozak 2102.14-1](https://www.inp.nsk.su/~kozak/adv/advh23.htm)・[Элемент](https://element-chel.ru/catalog/group871/product29847)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4463.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 6個 33,00 ₽ ／ iElectronic 在庫表示・数量なし 80 ₽ DIP14 |
| КР1554ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1554ТР2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1561ГГ1 | Rare | 海外 | [Митино С-10 100022536](https://s-10mitino.ru/s-10/position/?pos=100022536) DIP-16、41個・115.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh24.htm) |
| КР1561ИЕ20 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh24.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1561/kr1561ie20_dip16_mikroskhema_1990g/) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 20個 61.6 ₽ DIP16 |
| КР1561КП1 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh24.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1561/kr1561kp1_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4473.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Ай-Пи Электрон 20個 68.52 ₽ ／ iElectronic 在庫表示・数量なし 60 ₽ DIP16 |
| КР1561КП2 | Rare | 海外 | [Митино С-10 100032782](https://s-10mitino.ru/s-10/position/?pos=100032782) DIP-16、157個・115.00р. | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh24.htm) |
| КР1561КП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1561КТ3 | Rare | 海外 | [Kozak 201.14-1](https://www.inp.nsk.su/~kozak/adv/advh24.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1561/kr1561kt3_dip14_mikroskhema/)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4477.html) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 3個 68.8 ₽ DIP14 ／ iElectronic 在庫表示・数量なし 60 ₽ DIP14 |
| КР1561ЛЕ6 | Rare | 海外 | [Bereka 13427](https://bereka-radio.com.ua/index.php?path=12000_12026&route=product%2Fcategory) DIP-14、20個・5.80 UAH | 海外専門店で販売。照合先 [外形資料](https://www.inp.nsk.su/~kozak/adv/advh24.htm) |
| КР1561ПР1 | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022546) | 外形または価格を未確認 |
| КР1561ПУ4 | Rare | 海外 | [Kozak 238.16-1](https://www.inp.nsk.su/~kozak/adv/advh24.htm)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_1561/kr1561pu4_dip16_mikroskhema/) | 12/31　価格・個数・DIP表示を同一店舗で照合。Ай-Пи Электрон 101個 57.6 ₽ DIP16 |
| КР1564АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564АП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ИВ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ИД4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ИЕ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ИЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ИЕ19 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ИП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ИР8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ИР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ИР22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564КП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564КП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564КП13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛА2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛЕ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛЕ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564СП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ТМ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1564ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594АП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594АП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594АП9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594АП24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594АП25 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594АП26 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИД7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИД14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИЕ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИЕ18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИМ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИР8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИР22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИР24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИР29 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИР33 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИР35 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИР37 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИР40 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИР41 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ИР46 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594КП11 | Rare | 海外 | [Kozak 2103.16-8](https://www.inp.nsk.su/~kozak/adv/advh26.htm)・[Элемент](https://element-chel.ru/catalog/group871/product30270)・[iElectronic](https://www.ielectronic.ru/katalog/product/view/29/4546.html) | 12/31　数量・価格と別店のDIP表示を原綴りで照合。Элемент 4個 36,00 ₽ ／ iElectronic 在庫表示・数量なし 54 ₽ DIP16 |
| КР1594КП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛЕ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛИ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛИ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594СП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ТВ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ТЛ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КР1594ТР2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КС531ИК2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КС531ЛА12 | Rare | 海外 | [Bereka #77318](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory)・[Ай-Пи Электрон](https://ipelectron.ru/katalog/elektronnye_komponenty/integralnye_skhemy/integralnye_logicheskie_skhemy/standartnaya_tsifrovaya_logika/seriya_531/ks531la12_dip14_mikroskhema/) | 12/31　価格・個数・DIP表示を同一店舗で照合。Bereka 40個 4.60 UAH DIP-14 ／ Ай-Пи Электрон 75個 50.4 ₽ DIP14 |
| КС531ЛИ1 | Rare | 海外 | [Bereka 77320](https://bereka-radio.com.ua/index.php?path=12000_32106&route=product%2Fcategory) DIP-14、96個・3.60 UAH | 海外専門店で販売。照合先 [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022975) |
| КС555ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КС555ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КС555ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ТВ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ТВ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1531ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533АГ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533АП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533АП6 | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022323) | 外形または価格を未確認 |
| КФ1533АП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533АП9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533АП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533АП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533АП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533АП17 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИД3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИД4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИД7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИД14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИЕ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИЕ5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИЕ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИЕ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИЕ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИЕ12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИЕ13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИЕ18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИЕ19 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР26 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР27 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР29 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР30 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР32 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР33 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР34 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР35 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР37 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ИР38 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533КП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533КП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533КП13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛА2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛА8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛА9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛА10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛА21 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛА22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛА23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛЕ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛИ1 | 未判定 | 保留 | [Митино С-10](https://s-10mitino.ru/s-10/position/?pos=100022371) | 外形または価格を未確認 |
| КФ1533ЛИ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛИ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛИ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛЛ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛН2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛН7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛН8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛП8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛР4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ЛР13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533СП1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ТВ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ТВ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ТВ11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ТВ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ТМ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1533ТР2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554АП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554АП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554АП9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554АП24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ИР22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ИР35 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ИР40 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ИР41 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554КП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554КП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ЛИ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ЛП8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ТВ15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1554ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1561КТ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594АП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594АП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594АП9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594АП24 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594АП25 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594АП26 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИД7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИД14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИЕ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИЕ18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИР8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИР22 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИР33 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИР37 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИР40 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ИР41 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594КП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594КП12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594КП16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594КП18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ЛИ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ТЛ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| КФ1594ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М133ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М530КП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М530ЛА2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М530ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М530ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М530ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М530ЛН2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М530ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М530ЛР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М530ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М530ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533АГ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ИВ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ИД4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ИП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ИП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ИР11А | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛА2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛА9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛА12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛЕ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛИ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛИ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛН2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛР4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ТМ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| М533ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н133ИР13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н133ЛП9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н133ТВ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ГГ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ИД14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ИЕ16 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ИЕ17 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ИП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530КП2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530КП11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530КП14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ЛА2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ЛА9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ЛН2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ЛП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ТВ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ТВ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н530ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533АГ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533АГ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533АП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533АП4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533АП5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533АП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИД4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИД5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИД10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИД18 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИЕ10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИЕ19 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИМ5 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИМ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИП3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИП6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИР8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИР9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИР10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИР15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИР23 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ИР26 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533КП15 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛА1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛА2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛА3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛА4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛА9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛА10 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛА12 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛА13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛЕ4 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛИ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛИ3 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛИ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛЛ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛН2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛР11 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ЛР13 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ТВ6 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ТЛ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Н533ТР2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Р531ИД7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Р531ИД14 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Р531КП7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Р531ЛА9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Р531ЛЕ1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Р531ЛЕ7 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Р531ЛН1 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Р531ЛН2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Р531ТМ2 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Р531ТМ8 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
| Р531ТМ9 | 未判定 | 保留 | — | 対照資料のみ。小口流通は未調査 |
