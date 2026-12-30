# 統計

## 目次

- [構成](#構成)
- [スクリプトの実行方法](#スクリプトの実行方法)

統計学の要点をまとめたノートと、Pythonによる実験用スクリプト。

## 構成

- [01-descriptive-statistics](01-descriptive-statistics/README.md): 記述統計 (代表値・散布度・図・ジニ係数・価格指数)
  - [correlation](01-descriptive-statistics/correlation/README.md): 相関
- [02-probability](02-probability/README.md): 確率の基礎 (条件付き確率・変数変換・特性値・主要定理)
- [03-distribution](03-distribution/README.md): 分布
- [04-estimation](04-estimation/README.md): 推定 (推定量の性質・区間推定・最尤法)
- [05-statistical-test](05-statistical-test/README.md): 検定 (オッズ比・リスク比を含む)
- [06-analysis-of-variance](06-analysis-of-variance/README.md): 分散分析・多重比較・実験計画法
- [07-regression](07-regression/README.md): 回帰・線形モデル・モデル選択
- [08-multivariate-analysis](08-multivariate-analysis/README.md): 多変量解析・混合モデル
- [09-bayesian-statistics](09-bayesian-statistics/README.md): ベイズ統計・乱数生成・MCMC
- [10-time-series](10-time-series/README.md): 時系列モデル
  - [state-space-model](10-time-series/state-space-model/README.md): 状態空間モデル
- [11-stochastic-process](11-stochastic-process/README.md): 確率過程 (マルコフ連鎖・ポアソン過程・ブラウン運動)
  - [queueing-theory](11-stochastic-process/queueing-theory/README.md): 待ち行列理論
- [12-resampling-and-missing-data](12-resampling-and-missing-data/README.md): リサンプリング・欠測値・標本調査
- [13-causal-inference](13-causal-inference/README.md): 因果推論
- [14-survival-analysis](14-survival-analysis/README.md): 生存時間解析

## スクリプトの実行方法

必要なライブラリをインストールし、各スクリプトを実行する。結果のグラフが画面に表示される。

```bash
pip install -r requirements.txt
python 02-probability/central_limit.py
```
