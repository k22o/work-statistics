# 状態空間モデル

## 目次

- [定義](#定義)
  - [例: ローカルレベルモデル](#例-ローカルレベルモデル)
- [Kalman Filter](#kalman-filter)
  - [予測ステップ](#予測ステップ)
  - [更新ステップ](#更新ステップ)
  - [非線形な場合への拡張](#非線形な場合への拡張)
- [Particle Filter](#particle-filter)
- [手法の比較](#手法の比較)

## 定義

直接観測できない状態 $\boldsymbol{x}_t$ の時間変化と、そこから得られる観測値 $\boldsymbol{y}_t$ を、分けて表すモデル。

- 状態方程式: 1時点前の状態から、現在の状態が決まる過程 $p(\boldsymbol{x}_t|\boldsymbol{x}_{t-1})$
- 観測方程式: 現在の状態から、観測値が得られる過程 $p(\boldsymbol{y}_t|\boldsymbol{x}_t)$

状態の推定は、どの時点までの観測値を使うかで、以下の3つに分かれる。時刻 $s$ までの観測値を $\boldsymbol{y}_{1:s}$ とする。

| 名称 | 求める分布 | 用途 |
| --- | --- | --- |
| 予測 | $p(\boldsymbol{x}_t \mid \boldsymbol{y}_{1:s}) \ (s<t)$ | 将来の状態の推定 |
| フィルタリング | $p(\boldsymbol{x}_t \mid \boldsymbol{y}_{1:t})$ | 現在の状態の推定 |
| 平滑化 | $p(\boldsymbol{x}_t \mid \boldsymbol{y}_{1:T}) \ (t<T)$ | 過去の状態の、全データを用いた推定 |

フィルタリングは、以下の2ステップを時刻ごとに繰り返す。

$$
\begin{aligned}
p(\boldsymbol{x}_t|\boldsymbol{y}_{1:t-1}) &= \int p(\boldsymbol{x}_t|\boldsymbol{x}_{t-1})p(\boldsymbol{x}_{t-1}|\boldsymbol{y}_{1:t-1})d\boldsymbol{x}_{t-1} \\
p(\boldsymbol{x}_t|\boldsymbol{y}_{1:t}) &\propto p(\boldsymbol{y}_t|\boldsymbol{x}_t)p(\boldsymbol{x}_t|\boldsymbol{y}_{1:t-1})
\end{aligned}
$$

1行目を予測ステップ、2行目を更新ステップと呼ぶ。更新ステップは、予測した分布を事前分布とするベイズの定理である。

### 例: ローカルレベルモデル

最も単純なモデル。状態 (真の水準) がランダムウォークし、ノイズを加えて観測される。

$$
\begin{aligned}
x_t &= x_{t-1} + w_t, \quad w_t \sim N(0, \sigma_w^2) \\
y_t &= x_t + v_t, \quad v_t \sim N(0, \sigma_v^2)
\end{aligned}
$$

## Kalman Filter

状態方程式と観測方程式がともに線形で、ノイズが正規分布に従う場合 (線形ガウス状態空間モデル) に、フィルタリングの厳密解を求める方法。

$$
\begin{aligned}
\boldsymbol{x}_t &= F\boldsymbol{x}_{t-1} + \boldsymbol{w}_t, \quad \boldsymbol{w}_t \sim N(\boldsymbol{0}, Q) \\
\boldsymbol{y}_t &= H\boldsymbol{x}_t + \boldsymbol{v}_t, \quad \boldsymbol{v}_t \sim N(\boldsymbol{0}, R)
\end{aligned}
$$

この場合、状態の分布は常に正規分布となるので、平均 $\hat{\boldsymbol{x}}$ と分散共分散行列 $P$ だけを更新すればよい。添え字 $t|s$ は、時刻 $s$ までの観測値を用いた、時刻 $t$ の推定を表す。

### 予測ステップ

$$
\begin{aligned}
\hat{\boldsymbol{x}}_{t|t-1} &= F\hat{\boldsymbol{x}}_{t-1|t-1} \\
P_{t|t-1} &= FP_{t-1|t-1}F^T + Q
\end{aligned}
$$

### 更新ステップ

$$
\begin{aligned}
K_t &= P_{t|t-1}H^T(HP_{t|t-1}H^T+R)^{-1} \\
\hat{\boldsymbol{x}}_{t|t} &= \hat{\boldsymbol{x}}_{t|t-1} + K_t(\boldsymbol{y}_t - H\hat{\boldsymbol{x}}_{t|t-1}) \\
P_{t|t} &= (I - K_tH)P_{t|t-1}
\end{aligned}
$$

$K_t$ をカルマンゲインと呼ぶ。観測値と予測値の差を、どれだけ状態に反映するかを表す。観測ノイズ $R$ が大きいほどゲインは小さくなり、観測値より予測を重視する。

### 非線形な場合への拡張

- 拡張カルマンフィルタ (EKF): 非線形な関数を、推定値の周りで1次近似する。
- 無香カルマンフィルタ (UKF): 少数の代表点を非線形な関数で変換し、平均と分散を近似する。

## Particle Filter

状態の分布を、多数の粒子 (サンプル) $\boldsymbol{x}_t^{(i)} (i=1,2,...,N)$ で近似する方法。非線形なモデルや、ノイズが正規分布に従わないモデルにも使える。

以下を時刻ごとに繰り返す。

- (1) 予測: 各粒子を、状態方程式に従って遷移させる。 $\boldsymbol{x}_t^{(i)} \sim p(\boldsymbol{x}_t|\boldsymbol{x}_{t-1}^{(i)})$
- (2) 重み付け: 前時刻の重みに、観測値の尤度を掛ける。 $w_t^{(i)} \propto w_{t-1}^{(i)}p(\boldsymbol{y}_t|\boldsymbol{x}_t^{(i)})$ ( $\sum_i w_t^{(i)} = 1$ となるように正規化)
- (3) 推定: 重み付き平均 $\sum_i w_t^{(i)}\boldsymbol{x}_t^{(i)}$ で、状態の期待値を推定する。
- (4) リサンプリング: 重みに比例する確率で、粒子を復元抽出し、重みを全て $1/N$ に戻す。

リサンプリングは、一部の粒子に重みが集中して、残りの粒子が推定に寄与しなくなること (退化) を防ぐ。
一方、繰り返すと同じ粒子ばかりになり、多様性が失われる。そのため、重みの偏りが大きいときだけ行うこともある。

## 手法の比較

| | Kalman Filter | Particle Filter |
| --- | --- | --- |
| モデル | 線形 | 非線形でもよい |
| ノイズ | 正規分布 | 任意の分布 |
| 解 | 厳密解 | 近似解 (粒子数を増やすと精度が上がる) |
| 計算量 | 小さい | 大きい。状態の次元が高いと、必要な粒子数が急増する |
