# 線形モデル

## 目次

- [一般線形モデル (general linear model)](#一般線形モデル-general-linear-model)
  - [最小二乗推定量](#最小二乗推定量)
- [一般化線形モデル (generalized linear model; GLM)](#一般化線形モデル-generalized-linear-model-glm)
  - [逸脱度](#逸脱度)
- [混合効果モデル](#混合効果モデル)

## 一般線形モデル (general linear model)

$$\boldsymbol{y} = X\boldsymbol{\beta} + \boldsymbol{\epsilon}$$

- $\boldsymbol{\beta}$ は回帰係数、 $\boldsymbol{\epsilon}$ は誤差を表しており、線形回帰分析はこれに当たる。
- ANOVAやt検定などにも含まれる考え方。
- 一般線形モデルでは、誤差が正規分布に従うという仮定の下、最小二乗法によって残差平方和を最小化するようにしている (線形回帰では、最小二乗法も最尤法も辿り着く先は一緒)。

### 最小二乗推定量

残差平方和 $\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2$ を最小にする $\boldsymbol{\beta}$ は、 $X^TX$ が正則なら、以下の通りとなる。

$$\hat{\boldsymbol{\beta}} = (X^TX)^{-1}X^T\boldsymbol{y}$$

誤差の平均が0、分散が一定 $\sigma^2$ で、互いに無相関の場合、以下が成り立つ。

- $E[\hat{\boldsymbol{\beta}}] = \boldsymbol{\beta}$ (不偏)
- $V[\hat{\boldsymbol{\beta}}] = \sigma^2(X^TX)^{-1}$
- 線形な不偏推定量の中で、分散が最小となる (ガウス・マルコフの定理)。この性質に、正規分布の仮定は必要ない。

## 一般化線形モデル (generalized linear model; GLM)

一般線形モデルで仮定していた、誤差の正規分布性を緩め、指数型分布族の確率分布で表現できるようにしたもの。

Yが指数型分布族の確率分布に従うとする。指数型分布族は、BinやPo, N, ガンマなどの分布を含む。

$$
f(y;\theta,\phi) = \exp\left[\frac{y\theta-b(\theta)}{a(\phi)}+c(y,\phi)\right]
$$

このとき、 $E[Y] = b^{\prime}(\theta)$ 、 $V[Y] = b^{\prime\prime}(\theta)a(\phi)$ である。

このようなYの期待値 $\pi$ のなめらかな変換 $g$ (リンク関数と呼ぶ) をもちいて、以下のような回帰で表される。

$$
g(\pi) = \alpha + \boldsymbol{\beta}^T \boldsymbol{x}
$$

$g(\pi) = \theta$ となるリンク関数を、正準リンク関数と呼ぶ。代表的なモデルは以下の通り。

| 分布 | リンク関数 | モデル | 目的変数の例 |
| --- | --- | --- | --- |
| 正規分布 | 恒等 $\pi$ (正準) | 重回帰 | 連続値 |
| 二項分布 | ロジット $\log\frac{\pi}{1-\pi}$ (正準) | ロジスティック回帰 | 2値 |
| 二項分布 | プロビット $\Phi^{-1}(\pi)$ | プロビットモデル | 2値 |
| ポアソン分布 | 対数 $\log\pi$ (正準) | ポアソン回帰 | 回数 |

パラメータは最尤法で推定する。一般に解析的には解けないので、反復計算を用いる。

### 逸脱度

モデルの当てはまりの悪さを表す指標。対象のモデルの最大対数尤度を $\log L$ 、データに完全に当てはまるモデル (飽和モデル) の最大対数尤度を $\log L_{full}$ として、以下で定義する。

$$
D = 2(\log L_{full} - \log L)
$$

片方がもう片方を含む (入れ子の) 2つのモデルを比べる場合、逸脱度の差は、近似的にカイ二乗分布に従う。自由度は、パラメータ数の差である (尤度比検定)。

## 混合効果モデル

個人や地域ごとの違いを、変量効果 (確率変数) として加えたもの。同じ対象から繰り返し測定したデータのように、互いに独立ではないデータに用いる。

$$
\boldsymbol{y} = X\boldsymbol{\beta} + Z\boldsymbol{u} + \boldsymbol{\epsilon}, \quad \boldsymbol{u} \sim N(\boldsymbol{0}, G)
$$

- $\boldsymbol{\beta}$ : 固定効果。全体に共通する効果
- $\boldsymbol{u}$ : 変量効果。個人や地域ごとの効果

一般化線形モデルに変量効果を加えたものを、一般化線形混合モデル (GLMM) と呼ぶ。

各回帰モデルの詳細は[線形回帰](regression/README.md)を参照。
