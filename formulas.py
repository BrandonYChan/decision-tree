import math

def calculate_shannon_entropy(class_proportions:list[float]) -> float:
    assert sum([p for p in class_proportions if p < 0]) == 0, "Invalid: included neg. proportion"
    assert sum([p for p in class_proportions if p > 1]) == 0, "Invalid: included proportion > 100%"
    assert sum(class_proportions) == 1
    assert len(class_proportions) > 0
    
    evaluations = [0 if p==0 else -1*p*math.log(p, 2) for p in class_proportions]
    return sum(evaluations)
