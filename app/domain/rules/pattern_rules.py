from typing import List

def evaluate_pattern_material_match(patterns: List[str], materials: List[str]) -> float:
    if not patterns:
        return 1.0

    busy_patterns = [p.lower() for p in patterns if p.lower() in ["stripe", "check", "plaid", "herringbone", "pinstripe"]]
    
    if len(busy_patterns) >= 2:
        pattern_score = 0.60
    elif len(busy_patterns) == 1:
        pattern_score = 0.90
    else:
        pattern_score = 0.98

    unique_materials = set(m.lower() for m in materials if m)
    material_score = 0.95 if len(unique_materials) >= 2 else 0.85

    return round((pattern_score * 0.6) + (material_score * 0.4), 3)
