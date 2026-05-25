
import random
def generate_classical_bits(n):
    return ''.join(str(random.randint(0,1)) for _ in range(n))
