# キリル型番と 74 系の互換ロジック

[型番一覧](index.md) · [資料の登録先](../datasheets/K1_sources.json) · [74 系の照合記録](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/work-in-progress/2026-12-08_compatible_part_numbers.md)

下の番号は機能を比較するための入口です。К155・КМ155 は標準 TTL、К555 は 74LS の列を起点にします。74 系の動作例は別ファミリのことがあります。置き換える前に製造元、世代、外形、端子、入出力の条件を照合してください。

## 対応の根拠

- К155・КМ155 は Интеграл の1994年版カタログ（[印刷・PDF 20頁](https://electronika-5.ru/offtop/pk400/Integral_KK_1994.pdf#page=20)と[同21頁](https://electronika-5.ru/offtop/pk400/Integral_KK_1994.pdf#page=21)）の該当列、[対照表](https://microshemca.ru/analog1-1)と[機能索引](https://www.eham.ru/guide/chips/6.html)を参照しました。個々の資料は型番ページにあります。
- К555 は [РадиоЛоцман の 533 / 555 表](https://www.rlocman.ru/comp/koz/adv/advh18.htm)の К555・SN74LS 欄と [ECWorld の К555 表](https://www.ecworld.ru/support/ssf/K555.htm)で番号を照合しました。533・КМ555 の情報は別に扱います。
- [販売状況と査定](../docs/rarity.md)を分けて記録しました。出品者の対照番号に食い違いがある場合は資料の該当行を優先しています。

## 74 系から探す

### 74x00

[74x00 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x00/74x00.md)　2入力NAND

- [К155ЛА3 / K155LA3](parts/К155ЛА3/К155ЛА3.md)　7400 の機能と比較する。
- [К555ЛА3 / K555LA3](parts/К555ЛА3/К555ЛА3.md)　74LS00 の機能と比較する。

### 74x01

[74x01 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x01/74x01.md)　2入力NAND（オープンコレクタ）

- [К155ЛА8 / K155LA8](parts/К155ЛА8/К155ЛА8.md)　7401 の機能と比較する。

### 74x02

[74x02 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/03_nor_or_gates/74x02/74x02.md)　2入力NOR

- [К155ЛЕ1 / K155LE1](parts/К155ЛЕ1/К155ЛЕ1.md)　7402 の機能と比較する。
- [К555ЛЕ1 / K555LE1](parts/К555ЛЕ1/К555ЛЕ1.md)　74LS02 の機能と比較する。

### 74x03

[74x03 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x03/74x03.md)　2入力NAND（オープンコレクタ）

- [К155ЛА9 / K155LA9](parts/К155ЛА9/К155ЛА9.md)　7403 の機能と比較する。QRZ と出品に対応がある。Микросхемы の К155 欄は空白で、К555ЛА9 との混同にも注意。刻印の確認まで査定保留。
- [К555ЛА9 / K555LA9](parts/К555ЛА9/К555ЛА9.md)　74LS03 の機能と比較する。

### 74x04

[74x04 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x04/74x04.md)　インバータ

- [К155ЛН1 / K155LN1](parts/К155ЛН1/К155ЛН1.md)　7404 の機能と比較する。
- [К555ЛН1 / K555LN1](parts/К555ЛН1/К555ЛН1.md)　74LS04 の機能と比較する。

### 74x05

[74x05 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x05/74x05.md)　インバータ（オープンコレクタ）

- [К155ЛН2 / K155LN2](parts/К155ЛН2/К155ЛН2.md)　7405 の機能と比較する。

### 74x06

[74x06 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x06/74x06.md)　反転ドライバ

- [К155ЛН3 / K155LN3](parts/К155ЛН3/К155ЛН3.md)　7406 の機能と比較する。

### 74x07

[74x07 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x07/74x07.md)　非反転ドライバ

- [К155ЛП9 / K155LP9](parts/К155ЛП9/К155ЛП9.md)　7407 の機能と比較する。

### 74x08

[74x08 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x08/74x08.md)　2入力AND

- [К155ЛИ1 / K155LI1](parts/К155ЛИ1/К155ЛИ1.md)　7408 の機能と比較する。
- [К555ЛИ1 / K555LI1](parts/К555ЛИ1/К555ЛИ1.md)　74LS08 の機能と比較する。

### 74x10

[74x10 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x10/74x10.md)　3入力NAND

- [К155ЛА4 / K155LA4](parts/К155ЛА4/К155ЛА4.md)　7410 の機能と比較する。
- [К555ЛА4 / K555LA4](parts/К555ЛА4/К555ЛА4.md)　74LS10 の機能と比較する。

### 74x12

[74x12 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x12/74x12.md)　3入力NAND（オープンコレクタ）

- [К155ЛА10 / K155LA10](parts/К155ЛА10/К155ЛА10.md)　7412 の機能と比較する。

### 74x13

[74x13 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x13/74x13.md)　シュミット入力NAND

- [К155ТЛ1 / K155TL1](parts/К155ТЛ1/К155ТЛ1.md)　7413 の機能と比較する。

### 74x14

[74x14 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x14/74x14.md)　シュミットインバータ

- [К155ТЛ2 / K155TL2](parts/К155ТЛ2/К155ТЛ2.md)　7414 の機能と比較する。
- [К555ТЛ2 / K555TL2](parts/К555ТЛ2/К555ТЛ2.md)　74LS14 の機能と比較する。

### 74x16

[74x16 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x16/74x16.md)　反転バッファ

- [К155ЛН5 / K155LN5](parts/К155ЛН5/К155ЛН5.md)　7416 の機能と比較する。

### 74x17

[74x17 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x17/74x17.md)　非反転バッファ

- [К155ЛП4 / K155LP4](parts/К155ЛП4/К155ЛП4.md)　7417 の機能と比較する。

### 74x20

[74x20 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x20/74x20.md)　4入力NAND

- [К155ЛА1 / K155LA1](parts/К155ЛА1/К155ЛА1.md)　7420 の機能と比較する。
- [К555ЛА1 / K555LA1](parts/К555ЛА1/К555ЛА1.md)　74LS20 の機能と比較する。

### 74x23

[74x23 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/03_nor_or_gates/74x23/74x23.md)　ストローブ付きNOR（拡張対応）

- [К155ЛЕ2 / K155LE2](parts/К155ЛЕ2/К155ЛЕ2.md)　7423 の機能と比較する。

### 74x25

[74x25 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/03_nor_or_gates/74x25/74x25.md)　ストローブ付きNOR

- [К155ЛЕ3 / K155LE3](parts/К155ЛЕ3/К155ЛЕ3.md)　7425 の機能と比較する。

### 74x26

[74x26 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/03_nor_or_gates/74x26/74x26.md)　2入力NANDドライバ

- [К155ЛА11 / K155LA11](parts/К155ЛА11/К155ЛА11.md)　7426 の機能と比較する。

### 74x27

[74x27 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/03_nor_or_gates/74x27/74x27.md)　3入力NOR

- [К155ЛЕ4 / K155LE4](parts/К155ЛЕ4/К155ЛЕ4.md)　7427 の機能と比較する。

### 74x30

[74x30 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x30/74x30.md)　8入力NAND

- [К155ЛА2 / K155LA2](parts/К155ЛА2/К155ЛА2.md)　7430 の機能と比較する。
- [К555ЛА2 / K555LA2](parts/К555ЛА2/К555ЛА2.md)　74LS30 の機能と比較する。

### 74x32

[74x32 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/03_nor_or_gates/74x32/74x32.md)　2入力OR

- [К155ЛЛ1 / K155LL1](parts/К155ЛЛ1/К155ЛЛ1.md)　7432 の機能と比較する。
- [К555ЛЛ1 / K555LL1](parts/К555ЛЛ1/К555ЛЛ1.md)　74LS32 の機能と比較する。

### 74x37

[74x37 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x37/74x37.md)　NANDバッファ

- [К155ЛА12 / K155LA12](parts/К155ЛА12/К155ЛА12.md)　7437 の機能と比較する。

### 74x38

[74x38 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x38/74x38.md)　NANDバッファ（オープンコレクタ）

- [К155ЛА13 / K155LA13](parts/К155ЛА13/К155ЛА13.md)　7438 の機能と比較する。

### 74x40

[74x40 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x40/74x40.md)　4入力NANDバッファ

- [К155ЛА6 / K155LA6](parts/К155ЛА6/К155ЛА6.md)　7440 の機能と比較する。

### 74x50

[74x50 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x50/74x50.md)　拡張可能な積和反転ゲート

- [К1ЛР551 / K1LR551](parts/К1ЛР551/К1ЛР551.md)　後継表記は К155ЛР1 / K155LR1。[装置技術資料](https://djvu.online/file/SK39KkKa4AD9W)の印刷29頁、表8を参照。旧刻印への適用は要確認。

### 74x53

[74x53 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/02_nand_and_gates/74x53/74x53.md)　積和反転ゲート

- [К131ЛР3 / K131LR3](parts/К131ЛР3/К131ЛР3.md)　既存の照合記録は 74H53 との対応に限定している。標準 7453 と同じ配線を前提にしない。
- [К155ЛР3 / K155LR3](parts/К155ЛР3/К155ЛР3.md)　7453 の機能と比較する。カタログの対応は SN7453。ただし積項の入力数に 3 を含み、標準 SN7453N の 2-2-2-2 と異なる。К131ЛР3 とも区別する。

### 74x60

[74x60 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/17_expanders/74x60/74x60.md)　論理拡張器

- [К155ЛД1 / K155LD1](parts/К155ЛД1/К155ЛД1.md)　7460 の機能と比較する。

### 74x72

[74x72 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/05_flipflops_latches/74x72/74x72.md)　ゲート入力付きJKフリップフロップ

- [К155ТВ1 / K155TV1](parts/К155ТВ1/К155ТВ1.md)　7472 の機能と比較する。

### 74x74

[74x74 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/05_flipflops_latches/74x74/74x74.md)　Dフリップフロップ

- [К155ТМ2 / K155TM2](parts/К155ТМ2/К155ТМ2.md)　7474 の機能と比較する。
- [К555ТМ2 / K555TM2](parts/К555ТМ2/К555ТМ2.md)　74LS74 の機能と比較する。

### 74x75

[74x75 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/05_flipflops_latches/74x75/74x75.md)　Dラッチ

- [К155ТМ7 / K155TM7](parts/К155ТМ7/К155ТМ7.md)　7475 の機能と比較する。対照表では 7475。資料で回路数の記載が異なるため、ラッチの構成と端子は要確認。

### 74x81

[74x81 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/12_memory_storage/74x81/74x81.md)　16ビットRAM

- [К155РУ1 / K155RU1](parts/К155РУ1/К155РУ1.md)　7481 の機能と比較する。

### 74x83

[74x83 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/10_arithmetic/74x83/74x83.md)　4ビット加算器

- [К155ИМ3 / K155IM3](parts/К155ИМ3/К155ИМ3.md)　7483 の機能と比較する。

### 74x86

[74x86 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/04_xor_xnor_gates/74x86/74x86.md)　2入力XOR

- [К155ЛП5 / K155LP5](parts/К155ЛП5/К155ЛП5.md)　7486 の機能と比較する。
- [К555ЛП5 / K555LP5](parts/К555ЛП5/К555ЛП5.md)　74LS86 の機能と比較する。

### 74x89

[74x89 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/12_memory_storage/74x89/74x89.md)　64ビットRAM

- [К155РУ2 / K155RU2](parts/К155РУ2/К155РУ2.md)　7489 の機能と比較する。QRZ と EHAM で記憶構成の表記が異なる。販売欄の外形を含めて要照合。

### 74x90

[74x90 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/08_counters/74x90/74x90.md)　10進カウンタ

- [К155ИЕ2 / K155IE2](parts/К155ИЕ2/К155ИЕ2.md)　7490 の機能と比較する。
- [К555ИЕ2 / K555IE2](parts/К555ИЕ2/К555ИЕ2.md)　74LS90 の機能と比較する。

### 74x92

[74x92 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/08_counters/74x92/74x92.md)　12分周カウンタ

- [К155ИЕ4 / K155IE4](parts/К155ИЕ4/К155ИЕ4.md)　7492 の機能と比較する。

### 74x93

[74x93 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/08_counters/74x93/74x93.md)　2進カウンタ

- [К155ИЕ5 / K155IE5](parts/К155ИЕ5/К155ИЕ5.md)　7493 の機能と比較する。
- [К555ИЕ5 / K555IE5](parts/К555ИЕ5/К555ИЕ5.md)　74LS93 の機能と比較する。

### 74x95

[74x95 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/09_registers/74x95/74x95.md)　シフトレジスタ

- [К155ИР1 / K155IR1](parts/К155ИР1/К155ИР1.md)　7495 の機能と比較する。

### 74x97

[74x97 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/14_system_controllers_timing/74x97/74x97.md)　レートマルチプライヤ

- [К155ИЕ8 / K155IE8](parts/К155ИЕ8/К155ИЕ8.md)　7497 の機能と比較する。

### 74x112

[74x112 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/05_flipflops_latches/74x112/74x112.md)　JKフリップフロップ

- [К555ТВ9 / K555TV9](parts/К555ТВ9/К555ТВ9.md)　74LS112 の機能と比較する。

### 74x123

[74x123 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/16_analog_mixed_signal/74x123/74x123.md)　再トリガ可能な単安定マルチバイブレータ

- [К155АГ3 / K155AG3](parts/К155АГ3/К155АГ3.md)　74123 の機能と比較する。

### 74x125

[74x125 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x125/74x125.md)　3状態バッファ

- [К555ЛП8 / K555LP8](parts/К555ЛП8/К555ЛП8.md)　74LS125 の機能と比較する。
- [КМ155ЛП8 / KM155LP8](parts/КМ155ЛП8/КМ155ЛП8.md)　74125 の機能と比較する。К155ЛП8 と接頭辞が異なる。出品は SN74125J との比較。

### 74x128

[74x128 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/01_buffers_inverters/74x128/74x128.md)　NORドライバ

- [К155ЛЕ6 / K155LE6](parts/К155ЛЕ6/К155ЛЕ6.md)　74128 の機能と比較する。

### 74x138

[74x138 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/06_encoders_decoders/74x138/74x138.md)　3→8デコーダ

- [К555ИД7 / K555ID7](parts/К555ИД7/К555ИД7.md)　74LS138 の機能と比較する。

### 74x141

[74x141 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/06_encoders_decoders/74x141/74x141.md)　BCDデコーダ・ニキシー管ドライバ

- [К155ИД1 / K155ID1](parts/К155ИД1/К155ИД1.md)　SN74141N の動作例と К155ИД1 の照合記録を区別する。BCD 範囲外の挙動や定格は個別に確認する。

### 74x145

[74x145 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/06_encoders_decoders/74x145/74x145.md)　BCD→10進デコーダ

- [К155ИД10 / K155ID10](parts/К155ИД10/К155ИД10.md)　74145 の機能と比較する。販売欄の SN74154N は採用しない。Интеграл の対照表は ИД10 を SN74145、ИД3 を SN74154 と区別する。

### 74x151

[74x151 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/07_data_selectors_mux_demux/74x151/74x151.md)　8入力マルチプレクサ

- [К155КП7 / K155KP7](parts/К155КП7/К155КП7.md)　74151 の機能と比較する。
- [К555КП7 / K555KP7](parts/К555КП7/К555КП7.md)　74LS151 の機能と比較する。

### 74x153

[74x153 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/07_data_selectors_mux_demux/74x153/74x153.md)　4入力マルチプレクサ

- [К155КП2 / K155KP2](parts/К155КП2/К155КП2.md)　74153 の機能と比較する。
- [К555КП2 / K555KP2](parts/К555КП2/К555КП2.md)　74LS153 の機能と比較する。

### 74x154

[74x154 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/06_encoders_decoders/74x154/74x154.md)　4→16デコーダ

- [К155ИД3 / K155ID3](parts/К155ИД3/К155ИД3.md)　74154 の機能と比較する。同じ出品にある К155ИД10 は BCD デコーダ。両者の出力数が異なる。

### 74x155

[74x155 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/06_encoders_decoders/74x155/74x155.md)　2→4デコーダ

- [КМ155ИД4 / KM155ID4](parts/КМ155ИД4/КМ155ИД4.md)　74155 の機能と比較する。К155ИД4 と接頭辞が異なる。出品は SN74155J との比較。

### 74x160

[74x160 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/14_system_controllers_timing/74x160/74x160.md)　同期10進カウンタ

- [К155ИЕ9 / K155IE9](parts/К155ИЕ9/К155ИЕ9.md)　74160 の機能と比較する。

### 74x161

[74x161 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/14_system_controllers_timing/74x161/74x161.md)　同期2進カウンタ

- [К555ИЕ10 / K555IE10](parts/К555ИЕ10/К555ИЕ10.md)　74LS161 の機能と比較する。

### 74x175

[74x175 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/05_flipflops_latches/74x175/74x175.md)　Dフリップフロップ

- [К155ТМ8 / K155TM8](parts/К155ТМ8/К155ТМ8.md)　74175 の機能と比較する。

### 74x180

[74x180 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/11_error_detection_correction/74x180/74x180.md)　パリティ生成・検査

- [К155ИП2 / K155IP2](parts/К155ИП2/К155ИП2.md)　74180 の機能と比較する。

### 74x188

[74x188 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/12_memory_storage/74x188/74x188.md)　256ビットPROM

- [К155РЕ3 / K155RE3](parts/К155РЕ3/К155РЕ3.md)　74188 の機能と比較する。販売資料での対応候補。書き込み条件や未使用状態を保証しない。

### 74x192

[74x192 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/14_system_controllers_timing/74x192/74x192.md)　可逆10進カウンタ

- [К155ИЕ6 / K155IE6](parts/К155ИЕ6/К155ИЕ6.md)　74192 の機能と比較する。
- [К555ИЕ6 / K555IE6](parts/К555ИЕ6/К555ИЕ6.md)　74LS192 の機能と比較する。

### 74x193

[74x193 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/14_system_controllers_timing/74x193/74x193.md)　可逆2進カウンタ

- [К155ИЕ7 / K155IE7](parts/К155ИЕ7/К155ИЕ7.md)　74193 の機能と比較する。
- [К555ИЕ7 / K555IE7](parts/К555ИЕ7/К555ИЕ7.md)　74LS193 の機能と比較する。

### 74x198

[74x198 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/09_registers/74x198/74x198.md)　双方向シフトレジスタ

- [К155ИР13 / K155IR13](parts/К155ИР13/К155ИР13.md)　74198 の機能と比較する。

### 74x373

[74x373 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/05_flipflops_latches/74x373/74x373.md)　8ビットラッチ

- [К555ИР22 / K555IR22](parts/К555ИР22/К555ИР22.md)　74LS373 の機能と比較する。

### 74x374

[74x374 の動作例](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/usage/05_flipflops_latches/74x374/74x374.md)　8ビットDフリップフロップ

- [К555ИР23 / K555IR23](parts/К555ИР23/К555ИР23.md)　74LS374 の機能と比較する。

## 74 系のリンク先が未収録の番号

- 74121　[К155АГ1 / K155AG1](parts/К155АГ1/К155АГ1.md)　単安定マルチバイブレータ
- 74150　[К155КП1 / K155KP1](parts/К155КП1/К155КП1.md)　16入力マルチプレクサ
- 74152　[К155КП5 / K155KP5](parts/К155КП5/К155КП5.md)　8入力マルチプレクサ
- 7422　[К155ЛА7 / K155LA7](parts/К155ЛА7/К155ЛА7.md)　4入力NAND（オープンコレクタ）

## 資料照合

1. 刻印、製造元、改訂、外形を確認します。ラテン転写や後継表記を根拠にメーカーを補いません。
2. メーカー資料の注文表・外形図・端子図・機能表で対象品を確認します。推奨動作条件と絶対最大定格は別々に照合します。
3. 出典に資料番号、版、URL、参照日、SHA-256、読み取り箇所と信頼度を残します。データブックは印刷頁と PDF 頁を併記します。画像を目視し、信頼度 85% 未満の値は所有者の確認まで保留します。
4. 参考資料の登録、メーカー資料による確認、通電試験の結果を区別します。PDF の本文や画像は Git に含めません。
