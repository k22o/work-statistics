# 分布

## 目次

- [用語整理](#用語整理)
- [離散型](#離散型)
  - [ベルヌーイ分布 (Bernoulli distribution)](#ベルヌーイ分布-bernoulli-distribution)
  - [二項分布 (binomial distribution)](#二項分布-binomial-distribution)
  - [Poisson分布](#poisson分布)
  - [幾何分布 (geometric distribution)](#幾何分布-geometric-distribution)
  - [負の二項分布 (negative binomial distribution)](#負の二項分布-negative-binomial-distribution)
  - [超幾何分布 (hypergeometric distribution)](#超幾何分布-hypergeometric-distribution)
  - [多項分布 (multinomial distribution)](#多項分布-multinomial-distribution)
- [連続確率分布](#連続確率分布)
  - [一様分布 (uniform distribution)](#一様分布-uniform-distribution)
  - [正規分布 (normal distribution)](#正規分布-normal-distribution)
  - [指数分布 (exponential distribution)](#指数分布-exponential-distribution)
  - [beta分布](#beta分布)
  - [Gamma分布](#gamma分布)
  - [対数正規分布 (log-normal distribution)](#対数正規分布-log-normal-distribution)
  - [ワイブル分布 (Weibull distribution)](#ワイブル分布-weibull-distribution)
  - [コーシー分布 (Cauchy distribution)](#コーシー分布-cauchy-distribution)
  - [カイ二乗分布・t分布・F分布](#カイ二乗分布t分布f分布)
- [期待値と分散のまとめ](#期待値と分散のまとめ)
- [備考](#備考)
  - [無記憶性](#無記憶性)
  - [再生性](#再生性)
  - [特性関数の求め方](#特性関数の求め方)
- [多変量正規分布](#多変量正規分布)

## 用語整理

| 名称 | 関数 | 特徴 |
| ---- | ---- | ---- |
| 確率密度関数(PDF)  | $f(x)$ | 連続型確率変数がある値をとる事象の確率密度を記述 |
| 累積分布関数(CDF)  | $F_X(a) = P(X\leq a) = \int_{-\infty}^a f(x)dx$ | 下側。微分はPDF |
| 生存関数(SF)  | $S_X(a) = P(X>a) = \int_a^{\infty} f(x)dx$ | 上側。 $1-F_X(a)$ に等しい |
| 確率質量関数(PMF)  | $P(X=x)$ | 離散型確率変数にその値をとる確率を対応させる関数 |
|特性関数(CF)| $\phi_X(t) = E[e^{itX}]$ | 「特性関数の求め方」を参照。必ず存在する |
|ハザード関数| $h(x) = \frac{f(x)}{1-F(x)}$ | 対数生存関数の微分に負号をつけたものに等しい。ある地点まで生きているものが直後に死ぬ確率密度 |
|確率母関数|$G_X(s) = E[s^{X}] = \sum_x s^{x}P(X=x)$| 非負の整数値をとる離散型で用いる |
|積率母関数|$M_X(\theta) = E[e^{\theta X}] = \int e^{\theta x}f(x)dx$| 存在しない分布もある |

## 離散型
- 確率変数 $X$

### ベルヌーイ分布 (Bernoulli distribution)

$$ P(X=x) = p^x(1-p)^{1-x} \quad (x \in \{0, 1\}) $$

- $X \sim Bin(1, p)$
- 確率 $p$ で成功 (1)、確率 $1-p$ で失敗 (0) となる試行を、ベルヌーイ試行と呼ぶ。

### 二項分布 (binomial distribution)

$$ P(X=x) = {}_n C_x p^x(1-p)^{n-x} $$

- $X \sim Bin(n, p)$
- 成功確率 $p$ のベルヌーイ試行を、独立に $n$ 回繰り返したときの成功回数が従う分布である。
- 再生性を有する ( $p$ が等しい場合) -> $X + Y \sim Bin(n_1+n_2, p)$

### Poisson分布

$$ P(X=x) = e^{-\lambda} \frac{\lambda^x}{x!} $$

- $X \sim Po(\lambda)$
- 二項分布において、 $np = \lambda$ を一定にしつつ、 $n \rightarrow \infty$ として得られる
- すなわち、件数は多いが発生確率が低く、 $np$ が中程度の場合に見られる
- たとえば、単位時間当たりに客が平均 $\lambda$ で来る場合は、人数はpoisson分布で与えられる。
- 「単位時間内にx人が来る確率」
- 再生性を有する -> $X + Y \sim Po(\lambda_1 + \lambda_2)$

### 幾何分布 (geometric distribution)

$$ P(X=x) = p(1-p)^{x-1} $$

- $X \sim Ge(p)$
- ある事象が発生するまでの待ち時間を表すことが多い
- 「ある客が来てから、次にx時間後に客が来る確率」
- ベルヌーイ試行においては、初めて成功するまでの回数は幾何分布になる
- 無記憶性 $P(X=a+b|X>b) = P(X=a)$ を有する

### 負の二項分布 (negative binomial distribution)

$$ P(X=x) = {}_{r+x-1} C_x p^r(1-p)^x $$

- $X \sim NB(r, p)$
- ベルヌーイ試行で、 $r$ 回成功するまでに失敗した回数 $x$ の分布
- $r=1$ の場合、 $X+1$ は幾何分布 $Ge(p)$ に従う
- 分散が期待値より大きいので、Poisson分布では分散が足りない計数データ (過分散) に用いる

### 超幾何分布 (hypergeometric distribution)

$$ P(X=x) = \frac{ {}_K C_x \cdot {}_{N-K} C_{n-x} }{ {}_N C_n } $$

- 当たりが $K$ 個含まれる $N$ 個の集団から、 $n$ 個を非復元抽出したときの当たりの個数の分布
- 復元抽出なら、二項分布 $Bin(n, K/N)$ となる。 $N$ が $n$ より十分大きければ、両者はほぼ等しい
- Fisherの正確確率検定で用いる

### 多項分布 (multinomial distribution)

$$ P(X_1=x_1, ..., X_k=x_k) = \frac{n!}{x_1! \cdots x_k!} p_1^{x_1} \cdots p_k^{x_k} $$

- 二項分布を、結果が $k$ 種類ある場合に拡張したもの ( $\sum_i x_i = n$ , $\sum_i p_i = 1$ )
- $E[X_i] = np_i$ , $V[X_i] = np_i(1-p_i)$ , $Cov[X_i, X_j] = -np_ip_j \ (i \neq j)$

## 連続確率分布
- 確率密度関数(PDF) を $f(x)$ とする

### 一様分布 (uniform distribution)

$$ 
f(x) = \begin{cases} 
{\frac{1}{b-a} (a < x < b)} \\
{0 (otherwise)}
\end{cases}
$$

- $X \sim U(a, b)$

### 正規分布 (normal distribution)

$$ f(x) = \frac{1}{\sqrt{2\pi}\sigma} exp(-\frac{(x-\mu)^2}{2\sigma^2})$$

- $X \sim N(\mu, \sigma^2)$
- 特に $N(0, 1)$ を標準正規分布という
- 再生性を有する ( $X, Y$ が独立な場合) -> $aX + bY + c \sim N(a\mu_1 + b\mu_2 + c, a^2\sigma_1^2 + b^2\sigma_2^2)$

### 指数分布 (exponential distribution)

$$ f(x) = \begin{cases} 
{\lambda e^{-\lambda x} (x > 0)} \\
{0 (otherwise)}
\end{cases}$$

- $X \sim Ex(\lambda)$
- ある事象が発生するまでの待ち時間を表すことが多い
- 無記憶性を有する
- 幾何分布の連続版
- PDFが「x時間後に次に客がくる確率 (密度)」だとしたら、CDFは「x時間以内に客が来る確率」といえる

### beta分布
ここでは、第一種ベータ分布のみ記載する。

$$
\begin{aligned}
f(x;\alpha,\beta) &= \frac{x^{\alpha-1}(1-x)^{\beta-1}}{B(\alpha,\beta)} \\
B(\alpha, \beta) &= \int_0^1 t^{\alpha-1}(1-t)^{\beta-1}dt
\end{aligned}
$$

- $X \sim Be(\alpha, \beta)$
- 事前分布を $Be(\alpha, \beta)$ とする。二項分布 $Bin(n, p)$ に従う試行で、 $n$ 回中 $k$ 回成功したとき、 $p$ の事後分布は $Be(\alpha + k, \beta + n - k)$ となる。
- ベイズ統計において、二項分布を尤度とした、共役事前分布として用いられることが多い。
- $Be(1,1)$ は一様分布に相当する。

### Gamma分布

$$
\begin{aligned}
f(x;a,b) &= \frac{1}{\Gamma(a)b^a} x^{a-1}e^{-\frac{x}{b}} \\
\Gamma(a) &= \int_0^{\infty} t^{a-1}e^{-t}dt
\end{aligned}
$$

- $X \sim Ga(a, b)$
- $a$ を形状母数、 $b$ を尺度母数と呼ぶ。 $1/b$ を母数とする表記もあるので注意する。
- $Ga(1,b)$ は、 $Ex(1/b)$ に等しい
- $Ga(k/2,2)$ は、自由度 $k$ のカイ二乗分布に等しい
- 再生性を有する ( $b$ が等しい場合) -> $X + Y \sim Ga(a_1 + a_2, b)$
- ベイズ統計において、ポアソン分布を尤度とした、共役事前分布として用いられることが多い。

### 対数正規分布 (log-normal distribution)

$$ f(x) = \frac{1}{\sqrt{2\pi}\sigma x} \exp\left(-\frac{(\log x-\mu)^2}{2\sigma^2}\right) \quad (x > 0) $$

- $\log X \sim N(\mu, \sigma^2)$ となる $X$ の分布
- 所得のように、正の値をとり、右に裾が長いデータに用いる

### ワイブル分布 (Weibull distribution)

$$ f(x) = \frac{k}{\lambda}\left(\frac{x}{\lambda}\right)^{k-1} e^{-(x/\lambda)^k} \quad (x > 0) $$

- 故障までの時間を表すことが多い
- ハザード関数は $h(x) = \frac{k}{\lambda}(\frac{x}{\lambda})^{k-1}$ であり、 $k$ によって故障率の変化を表せる
  - $k<1$ : 時間とともに故障率が下がる (初期故障)
  - $k=1$ : 故障率が一定 (偶発故障)。指数分布 $Ex(1/\lambda)$ に等しい
  - $k>1$ : 時間とともに故障率が上がる (摩耗故障)

### コーシー分布 (Cauchy distribution)

$$ f(x) = \frac{1}{\pi(1+x^2)} $$

- 自由度1のt分布に等しい
- 裾が重く、期待値も分散も存在しない。そのため、大数法則や中心極限定理が成り立たない

### カイ二乗分布・t分布・F分布

| 分布 |　表記法  | 定義 | 前提 | 備考 | 
| ---- | ---- | ---- | ---- | ---- |
| カイ二乗分布  | $Y \sim \chi^2(k)$ | $$Y = \sum^k_{i=1} Z_i^2$$ | $Z_i \sim N(0, 1)$ が独立 | kを自由度と呼ぶ |
| t分布 | $t \sim t(k)$ | $$t=\frac{X}{\sqrt{Y/k}}$$ |$X \sim N(0,1)$, $Y\sim \chi^2(k)$ が独立 | $k \rightarrow \infty$ で $N(0,1)$ に一致する |
| F分布 | $F \sim F(k_1, k_2)$ | $$F=\frac{Y_1/k_1}{Y_2/k_2}$$ |$Y_1 \sim \chi^2(k_1)$, $Y_2 \sim \chi^2(k_2)$ が独立 | $t \sim t(k)$ なら $t^2 \sim F(1, k)$ |

## 期待値と分散のまとめ
| 分布 | 期待値 | 分散 |
| ---- | ---- | ---- |
| ベルヌーイ分布  | $p$ | $p(1-p)$ |
| 二項分布  | $np$ | $np(1-p)$ |
| Poisson分布 | $\lambda$ | $\lambda$ |
| 幾何分布  | $\frac{1}{p}$ | $\frac{1-p}{p^2}$ |
| 負の二項分布  | $\frac{r(1-p)}{p}$ | $\frac{r(1-p)}{p^2}$ |
| 超幾何分布  | $n\frac{K}{N}$ | $n\frac{K}{N}(1-\frac{K}{N})\frac{N-n}{N-1}$ |
| 一様分布  | $\frac{a+b}{2}$ | $\frac{(b-a)^2}{12}$ |
| 正規分布 | $\mu$ | $\sigma^2$ |
| 指数分布  | $\frac{1}{\lambda}$ | $\frac{1}{\lambda^2}$ |
| beta分布  | $\frac{\alpha}{\alpha + \beta}$ | $\frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$ |
| Gamma分布  | $ab$ | $ab^2$ |
| 対数正規分布  | $e^{\mu+\sigma^2/2}$ | $e^{2\mu+\sigma^2}(e^{\sigma^2}-1)$ |
| ワイブル分布  | $\lambda\Gamma(1+\frac{1}{k})$ | $\lambda^2\left(\Gamma(1+\frac{2}{k})-\Gamma(1+\frac{1}{k})^2\right)$ |
| カイ二乗分布 (自由度 $k$ ) | $k$ | $2k$ |
| t分布 (自由度 $k$ ) | $0$ ( $k>1$ ) | $\frac{k}{k-2}$ ( $k>2$ ) |

(注) 連続型確率変数の場合、最頻値は確率密度関数が最大となる点に相当する。

## 備考
### 無記憶性
以下の性質を無記憶性と呼ぶ。前までのことに依存せずに次の事象がおきることを表す。離散型では幾何分布、連続型では指数分布だけがこの性質を持つ。

$$P(X>a+b|X>b) = P(X>a)$$

例えば、指数分布では $P(X>a) = e^{-\lambda a}$ なので、左辺は $e^{-\lambda (a+b)}/e^{-\lambda b} = e^{-\lambda a}$ となり、右辺と一致する。

### 再生性
独立な確率変数 $X_1 \sim F_1$, $X_2 \sim F_2$ が同じ種類の分布に従うとする。 $X_1 + X_2$ も同じ種類の分布 $F$ に従うとき、再生性があるという。

たとえば、正規分布 $N(\mu_1, \sigma_1^2)$ と $N(\mu_2, \sigma_2^2)$ を仮定する。これらを足し合わせたデータは、 $N(\mu_1+\mu_2, \sigma_1^2+\sigma_2^2)$ の分布に従う。

### 特性関数の求め方
以下をRiemann–Stieltjes積分という。

$$\int_a^b fdg = \int_a^b f(x)dg(x)$$

特性関数は以下の通りである。

$$\phi_X(t) = E[e^{itX}] = \int_{-\infty}^{\infty} e^{itx} dF_X(x)$$

$\frac{dF_X(x)}{dx} = f(x)$ であるので、

$$
\phi_X(t) = \int_{-\infty}^{\infty} e^{itx} f_X(x)dx
$$

例えば、正規分布 $N(\mu, \sigma^2)$ の特性関数は $\phi_X(t) = \exp(i\mu t - \sigma^2t^2/2)$ である。
独立な確率変数の和の特性関数は、各特性関数の積になる。これを使うと、再生性を示せる。

## 多変量正規分布
確率変数 $\boldsymbol{X} = (X_1, X_2, ...,X_n)^T$ について、
以下のように多変量正規分布 $N(\boldsymbol{\mu}, \Sigma)$ を規定できる。

$$
f(\boldsymbol{x}) = \frac{1}{\sqrt{(2\pi)^n}\sqrt{\det\Sigma}} \exp\left(-\frac{1}{2}(\boldsymbol{x}-\boldsymbol{\mu})^T\Sigma^{-1}(\boldsymbol{x}-\boldsymbol{\mu})\right)
$$

ただし、 $\boldsymbol{\mu} = (\mu_1, \mu_2, ..., \mu_n)^T$ , $\Sigma(i,i) = \sigma_i^2$, $\Sigma(i,j) = \rho_{ij} \sigma_i\sigma_j$

とする。

このとき、周辺分布は、 $X_i \sim N(\mu_i, \sigma_i^2)$ である。
この確率密度関数を $f(x_i)$ とおけば、
また、条件付き分布 $P(\boldsymbol{X}|X_i=x_i)$ は、確率密度関数 $f(\boldsymbol{x}) / f(x_i)$ から求めることができる。 

特に、2変数の場合は、

$$
\begin{aligned}
E[X_2 | X_1 = x_1] &= \mu_2 + \rho \frac{\sigma_2}{\sigma_1} (x_1 - \mu_1) \\
V[X_2 | X_1 = x_1] &= \sigma_2^2 (1-\rho^2)
\end{aligned}
$$
