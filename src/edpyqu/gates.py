import numpy as np

# Identity
I = np.eye(2, dtype=complex)

# Pauli matrices and Hadamard
X = np.array([[0, 1],
              [1, 0]], dtype=complex)

Y = np.array([[0, -1j],
              [1j,  0]], dtype=complex)

Z = np.array([[1,  0],
              [0, -1]], dtype=complex)

H = (1 / np.sqrt(2)) * np.array([[1,  1],
                                 [1, -1]], dtype=complex)

# S gate: phase pi/2
S = np.array([
    [1, 0],
    [0, 1j]
], dtype=complex)

# T gate (often named P): phase pi/4
T = np.array([
    [1, 0],
    [0, np.exp(1j * np.pi / 4)]
], dtype=complex)

# alias P -> T
P = T

# Two-qubit CNOT (control qubit 0, target qubit 1) in standard ordering
CNOT_2Q = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 1, 0]
], dtype=complex)
