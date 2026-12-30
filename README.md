# 統計

## 目次

- [構成](#構成)
- [スクリプトの実行方法](#スクリプトの実行方法)

統計学の要点をまとめたノートと、Pythonによる実験用スクリプト。

## 構成

- [1-basic-theorem](1-basic-theorem/README.md): 特性値・基本定理
- [2-correlation](2-correlation/README.md): 相関
- [3-index](3-index/README.md): 指標
- [4-distribution](4-distribution/README.md): 分布
- [5-statistical-estimation](5-statistical-estimation/README.md): 推定
  - [likelihood](5-statistical-estimation/likelihood/README.md): 最尤推定・MAP推定・ベイズ推定
- [6-statistical-test](6-statistical-test/README.md): 検定
- [7-sampling](7-sampling/README.md): サンプリング手法
- [8-multivariate-analysis](8-multivariate-analysis/README.md): 多変量解析
- [9-model](9-model/README.md): モデリング
  - [1-linear-model](9-model/1-linear-model/README.md): 線形モデル
  - [2-time-series](9-model/2-time-series/README.md): 時系列モデル
  - [3- state-space-model](9-model/3-%20state-space-model/README.md): 状態空間モデル
- [others](others/README.md): その他 (欠測値・情報量基準・交差検証・リサンプリング)
- [queueing-theory](queueing-theory/README.md): 待ち行列理論

## スクリプトの実行方法

必要なライブラリをインストールし、各スクリプトを実行する。結果のグラフが画面に表示される。

```bash
pip install -r requirement.txt
python 1-basic-theorem/central_limit.py
```
