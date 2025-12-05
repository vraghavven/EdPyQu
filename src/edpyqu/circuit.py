from .state import QuantumState

class QuantumCircuit:
    def __init__(self, num_qubits):
        self.num_qubits = num_qubits
        # list of tuples: (U, targets, label)
        self.operations = []

    def add_gate(self, U, targets, label=None):
        self.operations.append((U, tuple(targets), label))

    def run(self, initial_state=None):
        if initial_state is None:
            state = QuantumState(self.num_qubits)
        else:
            state = initial_state.copy()

        for U, targets, _ in self.operations:
            state.apply_unitary(U, targets)
        return state
