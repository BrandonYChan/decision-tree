from formulas import calculate_shannon_entropy

def test_calculate_entropy() -> None:
    pure_node = [0.0,1.0]
    impure_node = [0.5, 0.5]
    assert calculate_shannon_entropy(pure_node)==0
    assert calculate_shannon_entropy(impure_node)==1