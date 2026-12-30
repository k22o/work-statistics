# -*- coding:utf-8 -*-
# ベルヌーイ試行の成功確率を、最尤推定・MAP推定・EAP推定で求めて比較する
import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt

TRUE_THETA = 0.7 # 真の成功確率
ALPHA, BETA = 2, 2 # 事前分布 Be(ALPHA, BETA) のパラメータ


# n回中k回成功したときの推定値を返す
def estimate(n, k):
    mle = k / n
    map_ = (ALPHA + k - 1) / (ALPHA + BETA + n - 2)
    eap = (ALPHA + k) / (ALPHA + BETA + n)
    return mle, map_, eap


def main():
    theta = np.linspace(0, 1, 500)

    for plot_pos, n in enumerate([5, 20, 100, 1000]):
        k = np.random.binomial(n, TRUE_THETA)
        mle, map_, eap = estimate(n, k)
        print(f"n={n}, k={k}: MLE={mle:.3f}, MAP={map_:.3f}, EAP={eap:.3f}")

        plt.subplot(2, 2, plot_pos+1)
        plt.plot(theta, stats.beta.pdf(theta, ALPHA, BETA), label="prior")
        plt.plot(theta, stats.beta.pdf(theta, ALPHA + k, BETA + n - k), label="posterior")
        plt.axvline(mle, ls="--", c="#777777", label="MLE")
        plt.title(f"n={n}")

    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
