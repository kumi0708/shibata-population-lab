# Shibata Population Lab

新潟県新発田市（自治体コード15206）の人口・人流分析コンソールです。

## 公開

GitHub Pages: `https://kumi0708.github.io/shibata-population-lab/`

## 実装状況

- 新発田市公式オープンデータの町丁目別人口・世帯・男女別人口を表示
- 令和8年10月の実データと令和5年データによる人口増減
- MapLibre GL JS、地理院タイル、deck.gl、Recharts
- 滞在人口・時間帯別人流・来訪者・将来推計は、未取得値を表示せず公式配布先を案内

## 開発

```bash
npm install
npm run dev
npm run typecheck
npm test
npm run build
npm run test:e2e
```

データの出典・ライセンス・未実装理由は [docs/DATA_SOURCES.md](docs/DATA_SOURCES.md) と [docs/IMPLEMENTATION_STATUS.md](docs/IMPLEMENTATION_STATUS.md) を参照してください。
