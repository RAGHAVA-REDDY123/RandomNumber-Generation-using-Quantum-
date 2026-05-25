
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

def get_superposition_state():
    qc = QuantumCircuit(1)
    qc.h(0)
    return Statevector.from_instruction(qc)

def get_basic_circuit_diagram():
    qc = QuantumCircuit(1,1)
    qc.h(0)
    qc.measure(0,0)
    return str(qc.draw(output='text'))
