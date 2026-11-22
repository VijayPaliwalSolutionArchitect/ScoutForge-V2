from evals.run_evals import run_evals_gate

def test_evals_gate_release_criteria():
    passed = run_evals_gate()
    assert passed is True
