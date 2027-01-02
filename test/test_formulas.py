from src.decision_tree.formulas import calc_entropy, calc_cond_entropy, calc_info_gain

def test_calculate_entropy() -> None:
    pure_node = [0.0,1.0]
    impure_node = [0.5, 0.5]
    assert calc_entropy(pure_node)==0
    assert calc_entropy(impure_node)==1

def test_calc_cond_entropy() -> None:
    feature_proportions = {
        "A": 1.0,
        "B": 0.0
    }
    conditional_class_proportions = {
        "A": [0.5, 0.5],
        "B": [1.0, 0.0]
    }
    assert calc_cond_entropy(feature_proportions, conditional_class_proportions) == 1.0

def test_calc_info_gain() -> None:
    entropy = 1
    conditional_entropy = 1
    assert calc_info_gain(entropy, conditional_entropy) == 0.0