from math import gcd
import matplotlib.pyplot as plt

# We need to define two basic functions to return all irreducible fractions on (0, 1) and the length of acontinued fraction.
def core4_fractions(Q):
    if Q < 2:
        print("Q must be at least 2.")
        return []

    fractions_list = []

    for q in range(2, Q + 1):
        for a in range(1, q):
            if gcd(a, q) == 1:
                fractions_list.append((a, q))

    return fractions_list

def core4_coefficients(a, q):
    coefficients = []
    
    while a != 0:
        coefficient = q // a  
        remainder = q % a     
        
        coefficients.append(coefficient)
        q = a
        a = remainder

    return coefficients

def core4_length(a, q):
    coeffs = core4_coefficients(a, q)
    return len(coeffs)
        
# fibonacci function:
def core4_fibonacci(n):
    a = 0
    b = 1
    for i in range(n):
        temp = a + b
        a = b
        b = temp
    return a
    
# the minimum denominator for each length.
def core4_minimum_denominators(Q):
    minimums = {}
    all_fractions = core4_fractions(Q)
    
    for fraction in all_fractions:
        a = fraction[0]
        q = fraction[1]
        
        k = core4_length(a, q)
        
        if k not in minimums:
            minimums[k] = (a, q)
            
    return minimums

print("Length | Minimum denominator | Fibonacci prediction")

minimums = core4_minimum_denominators(200)

ks = list(minimums.keys())
ks.sort()

for k in ks:
    a = minimums[k][0]
    q = minimums[k][1]
    
    predicted = core4_fibonacci(k + 2)
    
    print("  ", k, "   |        ", q, "         |       ", predicted)
    if q != predicted:
        print("Error! The prediction does not match.")
        
# That's check that our derivation is correct.

# Then calculate the counts c_Q(k) and probabilities P_Q(k).
# Distribution of lengths
def core4_distribution(Q):
    counts = {}

    for a, q in core4_fractions(Q):
        k = core4_length(a, q)
        if k not in counts:
            counts[k] = 0
        counts[k] += 1

    total = 0
    for k in counts:
        total += counts[k]

    max_length = max(counts.keys())
    ks = []
    probabilities = []
    mean = 0.0

    for k in range(1, max_length + 1):
        freq = counts.get(k, 0)
        prob = freq / total
        ks.append(k)
        probabilities.append(prob)
        mean += k * prob

    variance = 0.0
    for i in range(len(ks)):
        variance += (ks[i] - mean)**2 * probabilities[i]

    sd = variance ** 0.5

    result = {
        "Q": Q,
        "ks": ks,
        "probabilities": probabilities,
        "total": total,
        "mean": mean,
        "sd": sd,
        "max_length": max_length
    }

    return result

# From the question we have to test a few different Q values
Q_values = [20, 50, 100, 200]
results = []

# Here we use a basic for loop to store the results in a list
for q in Q_values:
    res = core4_distribution(q)
    results.append(res)

# Print a simple summary table
print("Q Value | Total Fractions | Mean Length | Standard Deviation | Max Length")
print("--------------------------------------------------------------------------")

for result in results:
    q_val = result["Q"]
    total_fracs = result["total"]
    mean_len = round(result["mean"], 4)
    std_dev = round(result["sd"], 4)
    max_len = result["max_length"]
    
    print("Q =", q_val, 
          " | Total =", total_fracs, 
          " | Mean =", mean_len, 
          " | SD =", std_dev, 
          " | Max =", max_len)


# Plotting
fig, axes = plt.subplots(2, 2, figsize=(10, 7), sharex=True, sharey=True)

max_length_all = 0
for r in results:
    if r["max_length"] > max_length_all:
        max_length_all = r["max_length"]

index = 0

for result in results:
    row = index // 2
    col = index % 2
    ax = axes[row, col]

    ax.bar(
        result["ks"],
        result["probabilities"],
        color="skyblue",
        edgecolor="black"
    )

    ax.set_title("Q = " + str(result["Q"]))
    ax.set_xlabel("Continued fraction length k")
    ax.set_ylabel("Probability P_Q(k)")

    ticks = []
    for i in range(1, max_length_all + 1):
        ticks.append(i)
    ax.set_xticks(ticks)

    index += 1

fig.suptitle("Distribution of continued fraction lengths")
fig.tight_layout()
plt.show()








