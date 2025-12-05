import numpy as np

def _int_to_bits(x, num_bits):
    return [(x >> (num_bits - 1 - i)) & 1 for i in range(num_bits)]

def _bits_to_int(bits):
    x = 0
    n = len(bits)
    for i, b in enumerate(bits):
        x |= (b << (n - 1 - i))
    return x

def build_full_unitary(U, num_qubits, targets):
    """
    Expand a k-qubit gate U to the full 2^n x 2^n matrix acting on 'targets'.
    targets: list of qubit indices where 0 = most-significant.
    """
    targets = list(targets)
    k = len(targets)
    dim = 2 ** num_qubits
    full = np.zeros((dim, dim), dtype=complex)

    for col in range(dim):
        bits_col = _int_to_bits(col, num_qubits)
        small_col_bits = [bits_col[q] for q in targets]
        small_col_index = _bits_to_int(small_col_bits)

        for small_row_index in range(2 ** k):
            small_row_bits = _int_to_bits(small_row_index, k)
            out_bits = bits_col.copy()
            for t_pos, q in enumerate(targets):
                out_bits[q] = small_row_bits[t_pos]

            row = _bits_to_int(out_bits)
            full[row, col] += U[small_row_index, small_col_index]

    return full

class QuantumState:
    def __init__(self, num_qubits, amplitudes=None):
        self.num_qubits = num_qubits
        dim = 2 ** num_qubits

        if amplitudes is None:
            self.state = np.zeros(dim, dtype=complex)
            self.state[0] = 1.0
        else:
            amps = np.asarray(amplitudes, dtype=complex)
            if amps.shape != (dim,):
                raise ValueError(f"Expected {dim} amplitudes, got {amps.shape}")
            norm = np.linalg.norm(amps)
            if norm == 0:
                raise ValueError("Amplitude vector has zero norm")
            self.state = amps / norm

    @classmethod
    def basis(cls, num_qubits, index):
        dim = 2 ** num_qubits
        if not (0 <= index < dim):
            raise ValueError("Basis index out of range")
        amps = np.zeros(dim, dtype=complex)
        amps[index] = 1.0
        return cls(num_qubits, amplitudes=amps)

    def copy(self):
        return QuantumState(self.num_qubits, amplitudes=self.state.copy())

    def apply_unitary(self, U, targets):
        full_U = build_full_unitary(U, self.num_qubits, targets)
        self.state = full_U @ self.state

    def measure_all(self, shots=1024, seed=None):
        if seed is not None:
            rng = np.random.default_rng(seed)
        else:
            rng = np.random.default_rng()

        probs = np.abs(self.state) ** 2
        dim = len(self.state)

        outcomes = rng.choice(dim, size=shots, p=probs)
        counts = {}
        for o in outcomes:
            bitstring = format(o, f"0{self.num_qubits}b")
            counts[bitstring] = counts.get(bitstring, 0) + 1
        return counts
