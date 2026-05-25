
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

def _noise_model():
    noise_model = NoiseModel()
    error = depolarizing_error(0.02, 1)
    noise_model.add_all_qubit_quantum_error(error, ['h','x'])
    return noise_model

def generate_quantum_bits(n, noise=False):
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0, 0)
    sim = AerSimulator(noise_model=_noise_model()) if noise else AerSimulator()
    compiled = transpile(qc, sim)
    result = sim.run(compiled, shots=n).result()
    counts = result.get_counts()
    bits = []
    for bit, count in counts.items():
        bits.extend([bit] * count)
    return ''.join(bits)

def generate_bell_bits(n, noise=False):
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0,1],[0,1])
    sim = AerSimulator(noise_model=_noise_model()) if noise else AerSimulator()
    compiled = transpile(qc, sim)
    result = sim.run(compiled, shots=max(1, n//2)).result()
    counts = result.get_counts()
    bits = []
    for bitpair, count in counts.items():
        for _ in range(count):
            bits.extend(list(bitpair))
    return ''.join(bits)[:n]
