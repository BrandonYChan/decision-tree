import math

LOG_BASE = 2

def calculate_shannon_entropy(class_proportions:list[float]) -> float:
    assert sum([p for p in class_proportions if p < 0]) == 0, "Invalid: included neg. proportion"
    assert sum([p for p in class_proportions if p > 1]) == 0, "Invalid: included proportion > 100%"
    assert sum(class_proportions) == 1, "Invalid: proportions must sum to 1"
    assert len(class_proportions) > 0, "Invalid: included negative proportion"
    
    entropy_summand = [0 if p==0 else -1*p*math.log(p, LOG_BASE) for p in class_proportions]
    return sum(entropy_summand)

def calculate_conditional_entropy( 
    feature_proportions:dict[str, float],
    conditional_class_proportions:dict[str, list[float]]
    ) -> float:    
    c_entropy_summand = []
    for feature, feature_p in feature_proportions.items():
        class_ps = conditional_class_proportions[feature]
        conditional_entropy = feature_p * calculate_shannon_entropy(class_ps)
        c_entropy_summand.append(conditional_entropy)
    return sum(c_entropy_summand)
    