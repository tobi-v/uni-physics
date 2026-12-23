# a
# you will need this
from qiskit.circuit.library import QFT
from qiskit.visualization import plot_histogram
N_COUNT = 8
a = 7
# superposition of counting qubits
qpe = QuantumCircuit(N_COUNT + 4)
qpe.x(N_COUNT)  # prepare the work register in |1>
for i in range(N_COUNT):
    qpe.h(i)

# apply controlled U**(2**i)
for i in range(N_COUNT):
    qpe.append(c_amod15(a, 2**i), [i] + list(range(N_COUNT, N_COUNT + 4)))

# inverse QFT
qpe.append(QFT(N_COUNT).inverse(), range(N_COUNT))

# draw circuit (fold=-1)
qpe.draw(fold=-1)

# Obtain the exact probabilities for measuring the counting register.
probabilities = Statevector.from_instruction(qpe).probabilities_dict(
    qargs=range(N_COUNT), decimals=30
)
print(probabilities)
plot_histogram(probabilities)


from fractions import Fraction

print("Binary\t\tDecimal Phase\tFraction")

for output, probability in probs.items():

    # convert binary number to int
    decimal = int(output, 2)

    # divide by 2**t
    phase = decimal / (2**N_COUNT)

    # fraction
    fraction = Fraction(phase).limit_denominator(15)

    # print result
    print(f"{output}\t{phase:.6f}\t\t{fraction}")