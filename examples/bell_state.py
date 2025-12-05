from edpyqu import QuantumCircuit, gates, visualize

def main():
    qc = QuantumCircuit(2)
    qc.add_gate(gates.H, [0], label="H")
    qc.add_gate(gates.CNOT_2Q, [0, 1], label="CNOT")

    print(visualize.circuit_to_ascii(qc))

    final_state = qc.run()
    print("Final state vector:", final_state.state)

    counts = final_state.measure_all(shots=1000, seed=42)
    print("Counts:", counts)

    visualize.plot_measurement_counts(counts, title="Bell state")

if __name__ == "__main__":
    main()
