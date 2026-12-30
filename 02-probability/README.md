# 確率の基礎

## 目次

- [特性値](#特性値)
  - [基礎的な特性値の定義](#基礎的な特性値の定義)
  - [期待値や分散の変換法則](#期待値や分散の変換法則)
  - [条件付き期待値と条件付き分散](#条件付き期待値と条件付き分散)
  - [その他の特性値](#その他の特性値)
  - [確率母関数・積率母関数と特性値](#確率母関数積率母関数と特性値)
- [主要定理](#主要定理)
  - [ベイズの定理 (Bayes' theorem)](#ベイズの定理-bayes-theorem)
  - [中心極限定理 (central limit theorem)](#中心極限定理-central-limit-theorem)
  - [大数法則 (law of large numbers)](#大数法則-law-of-large-numbers)
  - [チェビシェフの不等式 (Chebyshev's inequality)](#チェビシェフの不等式-chebyshevs-inequality)
  - [備考：確率収束](#備考確率収束)

## 特性値

### 基礎的な特性値の定義

- 期待値: $E[X]$
- 分散: $V[X] = E[(X-E[X])^2]$
- 共分散: $Cov[X,Y] = E[(X-E[X])(Y-E[Y])]$
- 相関係数: $\rho[X,Y] = \frac{Cov[X,Y]}{\sqrt{V[X]V[Y]}}$
- 偏相関係数: $\rho[X,Y|Z] = \frac{\rho[X,Y] - \rho[X,Z]\rho[Y,Z]}{\sqrt{(1-\rho[X,Z]^2)(1-\rho[Y,Z]^2)}}$

### 期待値や分散の変換法則

- $V[X] = E[X^2] - (E[X])^2$
- $Cov[X,Y] = E[XY] - E[X]E[Y]$
- $E[aX+bY+c] = aE[X]+bE[Y]+c$
- $V[aX+b] = a^2V[X]$
- $V[X\pm Y] = V[X] + V[Y] \pm 2Cov[X,Y]$

### 条件付き期待値と条件付き分散

- 全期待値の法則: $E[X] = E[E[X|Y]]$
- 全分散の法則: $V[X] = E[V[X|Y]] + V[E[X|Y]]$

### その他の特性値

期待値を $\mu$, 標準偏差を $\sigma$ とする。
- 変動係数: $\sigma/\mu$
- 歪度: $\frac{E[(X-\mu)^3]}{\sigma^3}$: 左右対称のとき0、右に裾が長いと正、左に裾が長いと負。
- 尖度: $\frac{E[(X-\mu)^4]}{\sigma^4}$: 正規分布のとき3、それより裾が重いと3より大きい。3を引いて、正規分布を0とする定義 (超過尖度) もある。

### 確率母関数・積率母関数と特性値

確率母関数 $G_1(s) = E[s^x]$ について、

- $G_1^\prime(1) = E[X]$
- $G_1^{\prime\prime}(1) = E[X(X-1)]$
- $V[X] = G_1^{\prime\prime}(1) + G_1^\prime(1) - (G_1^\prime(1))^2$

積率母関数 $G_2(\theta) = E[e^{\theta x}]$ について、

- $G_2^\prime(0) = E[X]$
- $G_2^{\prime\prime}(0) = E[X^2]$
- $V[X] = G_2^{\prime\prime}(0) - (G_2^\prime(0))^2$

というように、微分した値が特性値に関連している。
1階微分までの結果から平均、2階微分までの結果から分散などが求まる。

## 主要定理

### ベイズの定理 (Bayes' theorem)

- P(B): 事前分布
- P(B|A): 事後分布
- P(A|B): 尤度

$$ P(B|A) = \frac{P(A|B)P(B)}{P(A)}$$

すなわち、

$$P(B|A) \propto P(A|B)P(B)$$

分母の $P(A)$ は、互いに排反で全事象を覆う $B_i$ を用いて、 $P(A) = \sum_i P(A|B_i)P(B_i)$ と計算できる (全確率の公式)。

### 中心極限定理 (central limit theorem)

確率変数 $X_i$ が、互いに独立かつ、平均 $\mu$ 分散 $\sigma^2$ (いずれも有限) の同一の分布から生じるとき、その数が大きくなるに従い、標本平均 $\bar{X}$ の分布は $N(\mu, \sigma^2/n)$ に近づく。

### 大数法則 (law of large numbers)

nを大きくするほど、標本平均は $\mu$ に近づく。ただし、実数列の収束とは異なり、「確率収束をする」ということを定めた定理 (大数の弱法則)。
具体的には、中心極限定理と同様の前提において、

$$ \lim_{n \rightarrow \infty} P(|\bar{X}-\mu| \leq \epsilon) = 1, ^\forall \epsilon>0 $$

$$ \lim_{n \rightarrow \infty} P(|\bar{X}-\mu| > \epsilon) = 0, ^\forall \epsilon>0 $$

中心極限定理は「標本平均の分布の形」、大数法則は「標本平均の収束先」について述べている。

### チェビシェフの不等式 (Chebyshev's inequality)

$X$ が、平均 $\mu$ 、分散 $\sigma^2$ の分布に従うとき、任意の正の実数 $k$ について、以下の不等式 (チェビシェフ不等式) が成り立つ。

$$P(|X - \mu| \geq k\sigma) \leq \frac{1}{k^2}$$

これは、ざっくりとした確率を求めることや、各種確率論の証明に用いられる。

### 備考：確率収束

確率変数列 $X_n$ が値 $\alpha$ に確率収束するとは、以下で表される。

$$ \lim_{n \rightarrow \infty} P(|X_n-\alpha| > \epsilon) = 0, ^\forall \epsilon>0 $$
