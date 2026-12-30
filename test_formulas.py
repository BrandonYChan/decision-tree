from formulas import calculate_shannon_entropy, calculate_conditional_entropy, calculate_information_gain

def test_calculate_entropy() -> None:
    pure_node = [0.0,1.0]
    impure_node = [0.5, 0.5]
    assert calculate_shannon_entropy(pure_node)==0
    assert calculate_shannon_entropy(impure_node)==1

def test_calculate_conditional_entropy() -> None:
    feature_proportions = {
        "A": 1.0,
        "B": 0.0
    }
    conditional_class_proportions = {
        "A": [0.5, 0.5],
        "B": [1.0, 0.0]
    }
    assert calculate_conditional_entropy(feature_proportions, conditional_class_proportions) == 1.0

def test_calculate_information_gain() -> None:
    entropy = 1
    conditional_entropy = 1
    assert calculate_information_gain(entropy, conditional_entropy) == 0.0