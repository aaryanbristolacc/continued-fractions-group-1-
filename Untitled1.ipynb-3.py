import numpy as np
import random
from math import gcd, isqrt, log
import matplotlib.pyplot as plt



def sample_fractions(Q, N):
    fractions = []

#1 on first line, 2 on next... , and the total is just sum of all the lines. (single slash gives float not integer as well.)
    total = Q * (Q - 1) // 2

    while len(fractions) < N:

        r = random.randrange(total)

#isqrt is sqrt and then rounded down#
#turns list from 0, 12, 345, ... into denominator#
        q = (1 + isqrt(1 + 8*r)) // 2 + 1

        first = (q - 2) * (q - 1) // 2
        a = r - first + 1

        if gcd(a, q) == 1:
            fractions.append((a, q))

    return fractions











def cf_length(a, q):
#this is for the s1(x)#
    length = 0

#Euclidean algorithm without needing to use part 1 (using question 4)#
    while a != 0:
        a, q = q % a, a      # a/q -> q/a (->) (qmod(a))/a#
        length += 1  

    return length
#the euclidean algorithm here is used instead of math.floor as it keeps integers instead of floats, and is also more exact.




def gm(a, q):
    p = 0
    while a > 0:
        p += log(q // a) 
        a, q = q % a, a      
    return p








def calculate_S(fractions):

    S_one = []
    S_log = []

    for a, q in fractions:

# phi(x) = 1#
        S_one.append(cf_length(a, q))

# phi(x) = log(1/x)#
        S_log.append(gm(a, q))

    return np.array(S_one), np.array(S_log)








Q_values = [10**2, 10**3, 10**4, 10**5, 10**6]

mean_one = []
variance_one = []
means_log = []
variances_log = []
z_one = []
z_log = []

for Q in Q_values:

    fractions = sample_fractions(Q, 50000)

    S_one, S_log = calculate_S(fractions)

#for phi=1
    mu_one = np.mean(S_one)
    var_one = np.mean((S_one - mu_one)**2)

    mean_one.append(mu_one)
    variance_one.append(var_one)
#adding the z values as well, which are equal to (s-mew)/standard deviation
    z_one.append((S_one - mu_one) / np.sqrt(var_one))


    
#for phi = log...#
    mu_log = np.mean(S_log)
    var_log = np.mean((S_log - mu_log)**2)

    means_log.append(mu_log)
    variances_log.append(var_log)
    z_log.append((S_log - mu_log) / np.sqrt(var_log))







for i, Q in enumerate(Q_values):

    print("\nQ =", Q)

    print("For phi = 1:")
    print("Mean =", mean_one[i])
    print("Variance =", variance_one[i])
    print("standardised value z =", z_one[i])

    print("For phi = log(1/x):")
    print("Mean =", means_log[i])
    print("Variance =", variances_log[i])
    print("standardised value z =", z_log[i])






bins = np.linspace(-5, 5, 100)
x = np.linspace(-5, 5, 500)
normal = np.exp(-x**2 / 2) / np.sqrt(2 * np.pi)

fig, axes = plt.subplots(1, 2, figsize=(13, 5), sharey=True)
#sharey=True puts the plots side by side

for ax, z_list, title in [(axes[0], z_one, r"$\phi = 1$"),
                          (axes[1], z_log, r"$\phi(x) = \log\lfloor 1/x \rfloor$")]:
    for Q, z in zip(Q_values, z_list):
        ax.hist(z, bins=bins, density=True, histtype="step",
                linewidth=1.5, label=f"Q = {Q:.0e}")
    ax.set_title(title)
    ax.set_xlabel("standardised value z")
    ax.legend()

axes[0].set_ylabel("density")
plt.tight_layout()
plt.show()








## Conjecture of the shape:
### $\phi = 1: $
For the standardised value z, the density has a large peak near 0. As z
moves away from 0 in either direction the density decreases, and by |z| = 4 it
is very close to 0. The plots for the different values of Q are similar. At Q =
1e+02 (blue) the peak is slightly higher than for the others, 1e+03 is slightly
higher than the ones after it, and so on, until 1e+06 has the smallest peak. The
difference is most noticeable where the density is highest.

### $\phi = log(1/x):$
The density is close to 0 at z = -4 and then increases roughly
exponentially until about z = 1, where it drops sharply to 0. For z > 1 the
density has just dropped off to 0. The different values of Q make little difference to the shape or
size of the plot, but the smaller values give a slightly less smooth curve, and
the larger values give a smoother line.







## Conclusions we can make from this:
### $\Phi = 1$
We already know that for this value of phi, it is equivalent to finding the length of the continued fraction, and this in turn is equivalent to the number of steps needed to use in the euclidean algorithm (which is the suggested method for question 4.) Therefore, we can link this to the fact that the graph is tending to a bell curve. The number of steps is made up of many small, basically independent contributions, as the partial quotients of a typical fraction are similar to independent random variables, so by the central limit theorem the standardised length is approximately normally distributed. The mean and variance both grow roughly linearly in ln Q (the mean by about 1.94 per factor of 10 in Q), whereas for mew = log(1/x) the mean is about ln Q − 1/2 and the variance stays close to 1/4.




### $\phi = log(1/x)$
As it doesn't form the shape of a bell curve, we can say that the central limit theorem doesn't apply here, and thus only depends on the value of q. In fact, the graph forms an exponential graph with density against z. There is  a cutoff at z=1 due to the upper limit of q<Q(not a strict inequality here it is less or equal to), which means that z wont have a density of larger than 0 when z is larger than 1. Below the cutoff the density is approximately e^(z−1), which is highest at z = 1 and decays exponentially into a long left tail, because there are far more fractions with q close to Q than with small q. 



### Different values of Q:
We can also address the fact that larger values of Q give less spiky results: as the length gives only integer values, when Q is small, it wont give perfect results, and this is due to standard deviation being too small, causing the z values to be spaced further apart. This causes a non-smooth curve, and furthermore for phi = 1, the change in standard deviation compared to the (s-mew) means that the difference beween values of Q is smaller the further from 0 in either direction the graph goes.
There are differences in the mew = log... graphs for different values of Q because there are fewer distinct values of q at smaller Q.



Overall, the sum S_mew has a Gaussian limit when mew = 1 but a non-Gaussian limit when mew = log(1/x), so the asymptotic normality depends on the choice of mew.
