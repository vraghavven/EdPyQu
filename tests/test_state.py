from edpyqu import QuantumState

def test_initial_state_normalized():
    qs = QuantumState(2)
    # state vector amplitude squared sum == 1
    assert abs((qs.state * qs.state.conjugate()).sum() - 1.0) < 1e-12
