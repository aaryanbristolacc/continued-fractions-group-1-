from math import gcd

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


