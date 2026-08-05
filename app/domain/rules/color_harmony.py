import math
from typing import Tuple

def calculate_delta_e_2000(lab1: Tuple[float, float, float], lab2: Tuple[float, float, float]) -> float:
    L1, a1, b1 = lab1
    L2, a2, b2 = lab2

    avg_L = (L1 + L2) / 2.0
    C1 = math.sqrt(a1**2 + b1**2)
    C2 = math.sqrt(a2**2 + b2**2)
    avg_C = (C1 + C2) / 2.0

    G = 0.5 * (1.0 - math.sqrt(avg_C**7 / (avg_C**7 + 25.0**7)))
    a1_prime = (1.0 + G) * a1
    a2_prime = (1.0 + G) * a2

    C1_prime = math.sqrt(a1_prime**2 + b1**2)
    C2_prime = math.sqrt(a2_prime**2 + b2**2)
    avg_C_prime = (C1_prime + C2_prime) / 2.0

    h1_prime = math.degrees(math.atan2(b1, a1_prime)) % 360.0
    h2_prime = math.degrees(math.atan2(b2, a2_prime)) % 360.0

    if abs(h1_prime - h2_prime) <= 180.0:
        avg_H_prime = (h1_prime + h2_prime) / 2.0
    else:
        avg_H_prime = (h1_prime + h2_prime + 360.0) / 2.0

    T = (1.0 
         - 0.17 * math.cos(math.radians(avg_H_prime - 30.0)) 
         + 0.24 * math.cos(math.radians(2.0 * avg_H_prime)) 
         + 0.32 * math.cos(math.radians(3.0 * avg_H_prime + 6.0)) 
         - 0.20 * math.cos(math.radians(4.0 * avg_H_prime - 63.0)))

    delta_h_prime = h2_prime - h1_prime
    if abs(delta_h_prime) > 180.0:
        if h2_prime <= h1_prime:
            delta_h_prime += 360.0
        else:
            delta_h_prime -= 360.0

    delta_L_prime = L2 - L1
    delta_C_prime = C2_prime - C1_prime
    delta_H_prime = 2.0 * math.sqrt(C1_prime * C2_prime) * math.sin(math.radians(delta_h_prime / 2.0))

    S_L = 1.0 + (0.015 * (avg_L - 50.0)**2) / math.sqrt(20.0 + (avg_L - 50.0)**2)
    S_C = 1.0 + 0.045 * avg_C_prime
    S_H = 1.0 + 0.015 * avg_C_prime * T

    delta_ro = 30.0 * math.exp(-((avg_H_prime - 275.0) / 25.0)**2)
    R_C = 2.0 * math.sqrt(avg_C_prime**7 / (avg_C_prime**7 + 25.0**7))
    R_T = -math.sin(math.radians(2.0 * delta_ro)) * R_C

    k_L, k_C, k_H = 1.0, 1.0, 1.0

    delta_E = math.sqrt(
        (delta_L_prime / (k_L * S_L))**2 +
        (delta_C_prime / (k_C * S_C))**2 +
        (delta_H_prime / (k_H * S_H))**2 +
        R_T * (delta_C_prime / (k_C * S_C)) * (delta_H_prime / (k_H * S_H))
    )

    return round(delta_E, 2)

def evaluate_color_harmony_score(item_lab_colors: list[Tuple[float, float, float]]) -> float:
    if len(item_lab_colors) <= 1:
        return 1.0

    distances = []
    for i in range(len(item_lab_colors)):
        for j in range(i + 1, len(item_lab_colors)):
            dist = calculate_delta_e_2000(item_lab_colors[i], item_lab_colors[j])
            distances.append(dist)

    avg_dist = sum(distances) / len(distances)

    if 10.0 <= avg_dist <= 35.0:
        return 0.95
    elif 5.0 <= avg_dist < 10.0 or 35.0 < avg_dist <= 45.0:
        return 0.85
    elif avg_dist < 5.0:
        return 0.75
    else:
        return max(0.4, 1.0 - (avg_dist - 45.0) / 50.0)
