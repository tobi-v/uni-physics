from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram


# Circuit with 2 qubits and 2 classical bits
circuit = QuantumCircuit(2, 2)

# Hadamard gate on qubit 0
circuit.h(0)

# CX on control qubit 0 and target qubit 1
circuit.cx(0, 1)

# Map the quantum measurement to the classical bits
circuit.measure([0, 1], [0, 1])

simulator = AerSimulator()
compiled_circuit = transpile(circuit, simulator)

job = simulator.run(compiled_circuit, shots=1000)
result = job.result()

counts = result.get_counts()
print(f"Total count for 00 and 11 are: {counts}.")
circuit.draw()
plot_histogram(counts)