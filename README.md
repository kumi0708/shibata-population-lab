# Shibata Population Lab

新潟県新発田市の「住んでいる人」「その場所にいる人」「来訪者の居住地域」「人口の増減」「将来の人口推計」を、公開データの定義を保ったまま確認するための分析コンソールです。

コンセプトは **過去の新発田・現在の新発田・未来の新発田を比較する**。自治体コード `15206` を対象に、日本語UI、PC・スマートフォン対応、バックエンド不要の静的Webアプリとして構成しています。

## 公開ページ

- アプリ: [https://kumi0708.github.io/shibata-population-lab/](https://kumi0708.github.io/shibata-population-lab/)
- GitHub: [https://github.com/kumi0708/shibata-population-lab](https://github.com/kumi0708/shibata-population-lab)

GitHub Actionsで型チェック、単体テスト、ビルド、GitHub Pagesへのデプロイを実行します。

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
|滞在人口|未収録表示|国土交通省系の1kmメッシュ人流データ配布先を案内。取得できた実ファイルのみ追加する方針|
|時間帯別人流|未収録表示|公開データに存在する時間区分だけを扱う設計。未取得の時間を補間しない|
|来訪者・居住地域|未収録表示|居住地域集計または合法的に取得できるODデータがないため、架空の流動線を描画しない|
|人口増減|実装済み|同一地域コードの令和8年10月と令和5年の人口差分を表示|
|将来人口推計|未収録表示|国土数値情報の公式配布先と仕様を案内。全国大容量ファイルを無断で同梱しない|

## 同梱している実データ

`public/data/` に、調査・取得した新発田市公式CSVを配置しています。

- `residents_2026-11.csv`: 令和8年1月〜10月の町丁目字別人口・世帯数。画面では最新行の令和8年10月を表示。
- `residents_2023.csv`: 令和5年の月次町丁目字別人口・世帯数。人口増減の比較元と時系列グラフに使用。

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

## なぜ一部モードが未収録なのか

このアプリは実データのみを実績値として表示します。人流や将来推計は、公式データの配布単位・利用条件・秘匿処理を確認せずに値を作ると、住民人口との混同や誤った空間配分につながります。

そのため、次のケースでは安全側に倒しています。

- 安定した公式配布ファイルを取得できない
- データの時間区分や集計方法を確認できない
- 町丁目境界がCSVに含まれず、人口を境界へ推測配分する必要がある
- ODデータがなく、自治体間の移動矢印を作る根拠がない
- 全国ファイルが大容量で、公開条件を確認せずにブラウザへ同梱することになる

未収録モードは画面上で理由と公式配布ページを示し、他のモードは通常どおり利用できます。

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
├── scripts/validate_data.py  # CSVの文字コード・整合性検証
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

## 今後の拡張

- 公式の行政界・小地域境界を地域コードで結合し、結合率と未結合人口を表示
- MLIT人流データを期間別・新発田周辺に抽出して遅延ロード
- 250m将来人口推計を必要地域だけに前処理し、基準年との差分を表示
- CSV出力、URLクエリによる表示状態共有、地域比較
- モバイル向けパネル折りたたみとタッチ操作の強化

拡張時も、観測されていない値の補間、秘匿値の復元、根拠のない面積按分、架空のOD矢印の生成は行いません。

## 関連ドキュメント

- [データソース調査](docs/DATA_SOURCES.md)
- [実装状況](docs/IMPLEMENTATION_STATUS.md)
- [プロジェクト要件](AGENTS.md)
