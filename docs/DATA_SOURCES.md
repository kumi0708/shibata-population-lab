# データソース調査

調査日: 2026-12-01

|用途|公式ソース|状態|備考|
|---|---|---|---|
|住民人口|[新発田市オープンデータ](https://www.city.shibata.lg.jp/machidukuri/opendata/1024525.html)|同梱|CC BY 4.0。CSVは町丁目字別、月次、秘匿区分あり。|
|市全体推計人口|[新発田市 推計人口](https://www.city.shibata.lg.jp/machidukuri/about/toukei/jinko/1001760.html)|未同梱|Excel公開。住民基本台帳の町丁目データと定義が異なるため別系列。|
|全国人流|[G空間情報センター MLIT 1km FROM-TO](https://www.geospatial.jp/ckan/dataset/mlit-1km-fromto)|取得案内|配布ファイルは仕様・容量を確認してから期間別に追加する。架空値は同梱しない。|
|将来人口|[国土数値情報 250mメッシュ](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-mesh250r6.html)|取得案内|R6国政局推計、2020基準、2025〜2070年5年ごと、CC BY 4.0。全国GeoJSONは約1.18GBのためブラウザ同梱していない。|
|背景|[地理院タイル](https://maps.gsi.go.jp/development/ichiran.html)|利用|背景としてのみ使用。出典表示を画面内に固定。|

町丁目境界は今回取得したCSVに含まれないため、境界の形状や人口の空間配分は推測していない。UIは実データの表・ランキングに切り替える設計とする。
