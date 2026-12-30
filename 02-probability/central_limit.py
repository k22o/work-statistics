#-*- coding:utf-8 -*-

import matplotlib.pyplot as plt
import numpy as np
import numpy.random as rd

if __name__ == "__main__":

    '''
    中心極限定理の実験。
    Po(10)に従う100個の標本の平均を、loop_arr内で指定した回数だけ取る。
    標本平均の分布は、近似的にN(10, 10/100)となる。
    ループ数が増えるほど、ヒストグラムがこの分布の形に近くなる。
    '''

    lam = 10

    loop_arr = [50, 100, 300, 1000]
    
    for  plot_pos, loop_num in enumerate(loop_arr):
        average_arr = []
        for i in range(0, loop_num):
            x = rd.poisson(lam, 100)
            average_arr.append(np.average(x))

        plt.subplot(2, 2, plot_pos+1)
        plt.hist(average_arr, label=loop_num)

    plt.legend()
    plt.show()
