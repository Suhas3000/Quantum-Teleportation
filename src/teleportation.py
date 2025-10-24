# teleportation.py
# Quantum Teleportation Simulator
# Compatible with Python 3.12 + Qiskit 0.44+
# Visualizes circuit, histogram, and Bloch sphere

from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_histogram, plot_bloch_multivector
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt
import os

# Create 'outputs' folder if it doesn't exist
if not os.path.exists('../outputs'):
    os.makedirs('../outputs')

# -----------------------------
# Step 1: Create Quantum Circuit
# 3 qubits: Q0 = Alice's message, Q1 = Alice's entangled, Q2 = Bob's
# 2 classical bits for Alice's measurement
qc = QuantumCircuit(3, 2)

# Step 2: Prepare Alice's qubit (Q0) in a random superposition state
qc.h(0)   # Hadamard
qc.t(0)   # T gate for non-trivial state

# Step 3: Create entanglement between Q1 (Alice) and Q2 (Bob)
qc.h(1)
qc.cx(1, 2)

# Step 4: Teleport Alice's qubit to Bob
qc.cx(0, 1)  # CNOT Alice's message -> entangled qubit
qc.h(0)      # Hadamard on Alice's message

# Step 5: Measure Alice's qubits
qc.measure(0, 0)  # Q0 -> C0
qc.measure(1, 1)  # Q1 -> C1

# Step 6: Apply Bob's corrections using classical information
qc.cx(1, 2)  # X correction
qc.cz(0, 2)  # Z correction

# -----------------------------
# Visualize Circuit
fig = qc.draw('mpl')
fig.savefig('../outputs/circuit.png', dpi=200)
plt.show()

# -----------------------------
# Run Simulation using AerSimulator
simulator = AerSimulator()
compiled_circuit = transpile(qc, simulator)       # Prepare circuit
job = simulator.run(compiled_circuit, shots=1024) # Run
result = job.result()                              # Get results

# Get measurement counts
counts = result.get_counts()

# Plot Histogram
plot_histogram(counts).savefig('../outputs/histogram.png', dpi=200)
plt.show()

# -----------------------------
# Visualize Final State on Bloch Sphere
# Bob's qubit is Q2
state = Statevector.from_instruction(qc)
plot_bloch_multivector(state).savefig('../outputs/bloch_sphere.png', dpi=200)
plt.show()

# -----------------------------
# Print final counts
print("Measurement results (Alice's qubits):")
print(counts)
print("\nTeleportation complete! Check the 'outputs' folder for images.")
