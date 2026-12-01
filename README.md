# Shibata Population Lab

新潟県新発田市の「住んでいる人」「その場所にいる人」「来訪者の居住地域」「人口の増減」「将来の人口推計」を、公開データの定義を保ったまま確認するための分析コンソールです。

コンセプトは **過去の新発田・現在の新発田・未来の新発田を比較する**。自治体コード `15206` を対象に、日本語UI、PC・スマートフォン対応、バックエンド不要の静的Webアプリとして構成しています。

## 公開ページ

- アプリ: [https://kumi0708.github.io/shibata-population-lab/](https://kumi0708.github.io/shibata-population-lab/)
- GitHub: [https://github.com/kumi0708/shibata-population-lab](https://github.com/kumi0708/shibata-population-lab)

GitHub Actionsで型チェック、単体テスト、ビルド、GitHub Pagesへのデプロイを実行します。

![Shibata Population Lab desktop console](docs/screenshots/app-desktop.png)

## 画面の見方

画面は自治体分析室の共用管制表示をイメージしたダークコンソールです。地図を主図として大きく配置し、左側に操作条件、右側に選択地域の読み出し情報、下部に時系列操作を置いています。

- 上部のモードタブで6種類の分析視点を切り替えます。
- 左パネルで指標、基準期間、2D/3D、プリセット地点を操作します。
- 中央の地図はMapLibre GL JSと地理院タイルを使用します。
- deck.glのレイヤーで、実データの人口規模を地図上の点群として描画します。
- 右パネルには集計値、選択地域、データ基準日、出典、未収録理由を表示します。
- データが取得できないモードでは、推測値・架空の矢印・架空の境界を表示しません。

Evangelion-inspiredな画面表現は、橙色の機器ラベル、シアンの計測値、強い状態語、警告面、罫線、走査線、主図と補助情報の密度差で構成しています。作品のロゴ、キャラクター画像、公式フォントは使用していません。

## 実装済みの6モード

|モード|状態|内容|
|---|---|---|
|住民人口|実装済み|新発田市公式CSVの町丁目字別人口、世帯数、男女別人口、月次時系列を表示|
|滞在人口|実装済み|国土交通省の2019〜2021年・1kmメッシュ月平均滞在人口を2D/3D表示|
|時間帯別人流|実装済み|36か月、平日/休日/全日、昼間/深夜/終日の実在区分を再生・比較|
|来訪者・居住地域|実装済み|市内、県内他市町村、同一地方ブロック他県、地方ブロック外の4区分を表示|
|人口増減|実装済み|令和5年・令和8年の任意2時点を同一地域コードで比較し、増減数・率を表示|
|将来人口推計|実装済み|国土数値情報の新発田市内1,406個の250mメッシュを2020〜2070年で2D/3D表示|

## 同梱している実データ

`public/data/` には全国ファイルをそのまま置かず、新発田市だけを再現可能なスクリプトで抽出した公開可能データを配置しています。

- `residents_2026-11.csv`: 令和8年1月〜10月の町丁目字別人口・世帯数。画面では最新行の令和8年10月を表示。
- `residents_2023.csv`: 令和5年の月次町丁目字別人口・世帯数。人口増減の比較元と時系列グラフに使用。
- `flow.json`: 国土交通省の1kmメッシュ滞在人口と市区町村単位発地別集計。2019年1月〜2021年12月、526メッシュ、324条件。
- `projection.geojson`: 国土数値情報の250mメッシュ別将来推計人口から、新発田市コード15206の1,406メッシュを抽出。2020〜2070年（5年刻み）。

CSVの主な項目は次の通りです。

`年月（月末現在）`、`コード`、`町丁目字名`、`秘匿区分`、`世帯数`、`男`、`女`、`合計`

秘匿区分や秘匿処理によって合計値が男女合計と一致しない行があります。これは公開元の秘匿処理を保持した結果であり、欠損値をゼロとして補正していません。

## データソースとライセンス

- [新発田市オープンデータ](https://www.city.shibata.lg.jp/machidukuri/opendata/1024525.html)：町丁目字別人口・世帯数。ページ記載のクリエイティブ・コモンズ表示4.0国際ライセンスに従います。
- [新発田市の推計人口](https://www.city.shibata.lg.jp/machidukuri/about/toukei/jinko/1001760.html)：国勢調査を基に出生・死亡・転入・転出を加減した市全体の推計人口。町丁目別人口とは定義が異なるため、同じ系列として混ぜません。
- [全国の人流オープンデータ](https://www.geospatial.jp/ckan/dataset/mlit-1km-fromto)：国土交通省関連の人流データ配布元。実ファイルの仕様、期間、秘匿処理、再配布条件を確認してから利用します。
- [国土数値情報 250mメッシュ別将来推計人口](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-mesh250r6.html)：令和2年国勢調査を基準としたR6国政局推計。2025〜2070年を5年ごとに収録し、CC BY 4.0です。
- [地理院タイル](https://maps.gsi.go.jp/development/ichiran.html)：背景地図として利用し、画面内に出典を表示します。

詳しい調査日、空間粒度、時間粒度、推計方法、未取得理由は [docs/DATA_SOURCES.md](docs/DATA_SOURCES.md) を参照してください。

## データを誤解させないための制限

このアプリは実データのみを表示します。異なる統計を混ぜたり、公開されていない値を補間したりしません。

そのため、次のケースでは安全側に倒しています。

- 町丁目人口には結合可能な公式境界を同梱していないため、地図上に架空の点やポリゴンを描かず、表・ランキング・時系列で表示します。
- 人流の非公表値（10人未満等）はゼロにせず欠損のまま扱います。
- 居住地域別集計は「出発地」ではないため、架空のOD矢印や実移動経路を描きません。
- 将来人口は国勢調査ベースの公的推計であり、住民基本台帳の実績系列へ接続しません。
- 5年ごとの推計値の間を補間しません。

静的ファイルの取得に失敗した場合は、そのモードだけを `DATA OFFLINE` とし、ほかのモードを継続します。

## 技術構成

- React 19 / TypeScript
- Vite
- MapLibre GL JS
- deck.gl
- Recharts
- Python 3（データ検証）
- Vitest
- Playwright
- GitHub Actions / GitHub Pages

APIキー、有料API、バックエンド、データベースは使用していません。

## ディレクトリ構成

```text
.
├── public/data/              # 公開可能な前処理済み実データ
├── src/main.tsx              # アプリ、6モード、地図・チャート表示
├── src/styles.css            # コンソールUIとレスポンシブレイアウト
├── scripts/process_flow.py   # MLIT人流ZIPから新発田市を抽出
├── scripts/process_projection.py # 250m将来人口GeoJSONから新発田市を抽出
├── scripts/validate_data.py  # CSV/JSON/GeoJSONの整合性検証
├── tests/                    # Vitest / Playwright
├── docs/                     # 出典・実装状況
├── .github/workflows/        # GitHub Pagesデプロイ
└── AGENTS.md                 # プロジェクト要件
```

## ローカル開発

Node.js 22以降を推奨します。依存関係をインストールして開発サーバーを起動します。

```bash
npm install
npm run dev
```

ブラウザで `http://localhost:5173/shibata-population-lab/` を開きます。

## 検証コマンド

```bash
npm run typecheck
npm test
python3 scripts/validate_data.py
npm run build
npm run preview
npm run test:e2e
```

Playwrightのブラウザが未インストールの場合は、最初に `npx playwright install chromium` を実行します。

## GitHub Pagesへのデプロイ

`main` ブランチへpushすると `.github/workflows/pages.yml` が起動します。

1. `npm ci`
2. `npm run typecheck`
3. `npm run test`
4. `npm run build`
5. `dist/` をPages Artifactとして登録
6. GitHub Pagesへデプロイ

Viteの `base` は `/shibata-population-lab/` に設定済みです。静的データは `import.meta.env.BASE_URL` 経由で参照します。

## 共通操作

- `CSV EXPORT`: 現在表示しているモード・期間・条件のデータを書き出します。
- URLクエリ: モード、2D/3D、期間、曜日、時間帯、推計年を共有できます。
- ブラウザ保存: 主要表示設定を `localStorage` に保存します。
- 地域検索: 町丁目字名から公式地域コードの行を選択できます。
- 地図選択: 1km/250mメッシュをホバー・クリックして値を確認できます。
- 時系列: 前後移動、再生、停止、スライダー操作に対応します。

今後は、町丁目人口と公式境界のコード結合、複数地域比較、データの期間別遅延ロードを進めます。

拡張時も、観測されていない値の補間、秘匿値の復元、根拠のない面積按分、架空のOD矢印の生成は行いません。

## 関連ドキュメント

- [データソース調査](docs/DATA_SOURCES.md)
- [実装状況](docs/IMPLEMENTATION_STATUS.md)
- [プロジェクト要件](AGENTS.md)
