
import math
def analyze_bits(bits):
    zeros = bits.count('0')
    ones = bits.count('1')
    total = max(1, len(bits))
    p0 = zeros / total
    p1 = ones / total
    entropy = 0
    for p in [p0, p1]:
        if p > 0:
            entropy -= p * math.log2(p)
    return {'zeros': zeros, 'ones': ones, 'p0': p0, 'p1': p1, 'entropy': entropy}
