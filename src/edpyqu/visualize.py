import numpy as np
import matplotlib.pyplot as plt

def single_qubit_bloch_coords(state_vector):
    alpha, beta = state_vector
    rho = np.outer(state_vector, np.conjugate(state_vector))

    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)

    x = np.real(np.trace(rho @ sx))
    y = np.real(np.trace(rho @ sy))
    z = np.real(np.trace(rho @ sz))
    return x, y, z

def plot_bloch_sphere(state_vector, title="Bloch sphere"):
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

    x, y, z = single_qubit_bloch_coords(state_vector)

    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")

    u = np.linspace(0, 2 * np.pi, 50)
    v = np.linspace(0, np.pi, 25)
    xs = np.outer(np.cos(u), np.sin(v))
    ys = np.outer(np.sin(u), np.sin(v))
    zs = np.outer(np.ones_like(u), np.cos(v))
    ax.plot_wireframe(xs, ys, zs, linewidth=0.3, alpha=0.5)

    ax.quiver(0, 0, 0, 1, 0, 0)
    ax.quiver(0, 0, 0, 0, 1, 0)
    ax.quiver(0, 0, 0, 0, 0, 1)

    ax.quiver(0, 0, 0, x, y, z, linewidth=2)

    ax.set_title(title)
    ax.set_box_aspect([1, 1, 1])
    plt.show()

def plot_measurement_counts(counts, title="Measurement results"):
    bitstrings = sorted(counts.keys())
    values = [counts[b] for b in bitstrings]

    plt.figure()
    plt.bar(bitstrings, values)
    plt.xlabel("Bitstring")
    plt.ylabel("Counts")
    plt.title(title)
    plt.tight_layout()
    plt.show()

def circuit_to_ascii(circuit):
    num_qubits = circuit.num_qubits
    depth = len(circuit.operations)

    lines = [["---" for _ in range(depth + 1)] for _ in range(num_qubits)]

    for col, (_, targets, label) in enumerate(circuit.operations, start=1):
        if len(targets) == 1:
            q = targets[0]
            gate_label = label or "G"
            lines[q][col] = f"-{gate_label}-"
        elif len(targets) == 2:
            q0, q1 = targets
            ctrl = min(q0, q1)
            tgt = max(q0, q1)
            lines[ctrl][col] = "-●-"
            lines[tgt][col] = "-X-"

    ascii_lines = []
    for qi in range(num_qubits):
        row = f"q{qi}: " + "".join(lines[qi])
        ascii_lines.append(row)
    return "\n".join(ascii_lines)
