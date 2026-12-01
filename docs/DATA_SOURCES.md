# データソース調査

調査日: 2026-12-01

|用途|公式ソース|状態|備考|
|---|---|---|---|
|住民人口|[新発田市オープンデータ](https://www.city.shibata.lg.jp/machidukuri/opendata/1024525.html)|同梱|CC BY 4.0。CSVは町丁目字別、月次、秘匿区分あり。|
|市全体推計人口|[新発田市 推計人口](https://www.city.shibata.lg.jp/machidukuri/about/toukei/jinko/1001760.html)|未同梱|Excel公開。住民基本台帳の町丁目データと定義が異なるため別系列。|
|全国人流|[G空間情報センター MLIT 1km FROM-TO](https://www.geospatial.jp/ckan/dataset/mlit-1km-fromto)|新発田市抽出を同梱|2019〜2021年、月平均、1kmメッシュ。曜日区分0/1/2、時間区分0/1/2。政府標準利用規約。|
|将来人口|[国土数値情報 250mメッシュ](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-mesh250r6.html)|新発田市抽出を同梱|R6国政局推計、2020基準、2025〜2070年5年ごと、CC BY 4.0。都道府県ZIPから自治体コード15206だけを抽出。|
|背景|[地理院タイル](https://maps.gsi.go.jp/development/ichiran.html)|利用|背景としてのみ使用。出典表示を画面内に固定。|

人流の `dayflag` は0=休日、1=平日、2=全日、`timezone` は0=昼間（11〜14時台）、1=深夜（1〜4時台）、2=終日。終日値を昼夜の単純合計とはみなさない。`from_area` は0=同一市区町村、1=同一県内他市町村、2=同一地方ブロック他県、3=地方ブロック外。居住地分類であり移動出発地ではない。

町丁目境界はCSVに含まれないため、境界や人口の空間配分は推測していない。人流の非公表レコードは欠損、将来人口は公的推計として表示する。取得元ZIPは `data/raw/`（Git管理外）へ置き、`scripts/process_flow.py` と `scripts/process_projection.py` で再生成する。
