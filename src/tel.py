# teleportation_professional.py
# Quantum Teleportation Simulator (Professor-Ready)
# Python 3.12 + Qiskit 0.44+
# Includes labeled steps, colorful Bloch Sphere, circuit & histogram visuals

from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_histogram, plot_bloch_multivector
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt
import os

# -----------------------------
# Create 'outputs' folder if it doesn't exist
if not os.path.exists('../outputs'):
    os.makedirs('../outputs')

# -----------------------------
# STEP 1: Initialize Quantum Circuit
# 3 qubits: Q0 = Alice's message, Q1 = Alice's entangled, Q2 = Bob's
# 2 classical bits for Alice's measurement
qc = QuantumCircuit(3, 2)
print("STEP 1: Quantum circuit initialized with 3 qubits and 2 classical bits.")

# -----------------------------
# STEP 2: Prepare Alice's qubit (Q0)
# Random superposition to make teleportation non-trivial
qc.h(0)
qc.t(0)
print("STEP 2: Alice's qubit prepared in a random superposition state.")

# -----------------------------
# STEP 3: Entangle Q1 (Alice) and Q2 (Bob)
qc.h(1)
qc.cx(1, 2)
print("STEP 3: Entanglement created between Alice's and Bob's qubits.")

# -----------------------------
# STEP 4: Teleportation operations (Alice's side)
qc.cx(0, 1)  # CNOT: Alice's message -> her entangled qubit
qc.h(0)      # Hadamard on Alice's message
print("STEP 4: Teleportation operations applied on Alice's qubits.")

# -----------------------------
# STEP 5: Measure Alice's qubits
qc.measure(0, 0)
qc.measure(1, 1)
print("STEP 5: Alice's qubits measured, classical information sent to Bob.")

# -----------------------------
# STEP 6: Bob applies corrections
qc.cx(1, 2)  # X correction
qc.cz(0, 2)  # Z correction
print("STEP 6: Bob applies corrections based on Alice's measurement.")

# -----------------------------
# STEP 7: Visualize Circuit
fig = qc.draw('mpl')
fig.savefig('../outputs/circuit.png', dpi=200)
plt.show()
print("STEP 7: Circuit diagram saved to 'outputs/circuit.png'.")

# -----------------------------
# STEP 8: Run Simulation
simulator = AerSimulator()
compiled_circuit = transpile(qc, simulator)
job = simulator.run(compiled_circuit, shots=1024)
result = job.result()
counts = result.get_counts()

# Histogram
plot_histogram(counts).savefig('../outputs/histogram.png', dpi=200)
plt.show()
print("STEP 8: Measurement histogram saved to 'outputs/histogram.png'.")

# -----------------------------
# STEP 9: Visualize final state on Bloch Sphere
# Focus on Bob's qubit (Q2)
state = Statevector.from_instruction(qc)
bloch_fig = plot_bloch_multivector(state)
bloch_fig.savefig('../outputs/bloch_sphere.png', dpi=200)
plt.show()
print("STEP 9: Bob's qubit visualized on Bloch sphere, saved to 'outputs/bloch_sphere.png'.")

# -----------------------------
# STEP 10: Print Results
print("\nSTEP 10: Measurement results (Alice's qubits):")
print(counts)
print("\nQuantum teleportation complete! Check the 'outputs' folder for all visuals.")
