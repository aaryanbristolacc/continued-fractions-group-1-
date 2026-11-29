# Find the reduced fractions up to Q
def core4_fractions(Q):
    fractions = []
    for q in range(2, Q + 1):
        for a in range(1, q):
            if gcd(a, q) == 1:
                fractions.append((a, q))
    return fractions

