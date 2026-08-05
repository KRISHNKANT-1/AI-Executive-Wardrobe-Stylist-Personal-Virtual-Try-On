from typing import List, Dict

FORMALITY_SCALE: Dict[str, int] = {
    "casual": 1,
    "smart_casual": 2,
    "business_casual": 3,
    "formal_business": 4,
    "ceremonial": 5
}

CONSERVATISM_REQUIREMENT: Dict[str, int] = {
    "relaxed": 2,
    "moderate": 3,
    "strict": 4,
    "ultra_formal": 5
}

def evaluate_formality_score(item_formalities: List[str], occasion_conservatism: str) -> float:
    if not item_formalities:
        return 0.0

    numeric_formalities = [FORMALITY_SCALE.get(f.lower(), 3) for f in item_formalities]
    target_formality = CONSERVATISM_REQUIREMENT.get(occasion_conservatism.lower(), 3)

    avg_item_formality = sum(numeric_formalities) / len(numeric_formalities)
    max_diff = max(abs(f1 - f2) for f1 in numeric_formalities for f2 in numeric_formalities)

    variance_score = max(0.0, 1.0 - (max_diff * 0.25))
    target_diff = abs(avg_item_formality - target_formality)
    target_score = max(0.0, 1.0 - (target_diff * 0.20))

    return round((variance_score * 0.5) + (target_score * 0.5), 3)
