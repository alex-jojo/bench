---
name: state-prediction-q03-h14
description: |
  Supported Rules:
---

The skill identifies the rearrangement rules for keys K1, K2, and K3 based on the trajectory. Here's the analysis:

### Supported Rules:
1. **K2 (R)**: When both red cards are in the **right half** (positions 4–6), swap them with the **green cards in the left half** (positions 1–3).  
   - **Example**: Initial red cards at positions 4–5 (R34, R50) are swapped with green cards at positions 1–2 (G7, G49), resulting in green cards at 2–3 and red cards at 4–5.

2. **K1 (G)**: When both green cards are in the **left half** (positions 1–3), swap them with the **red cards in the right half** (positions 4–6).  
   - **Example**: Green cards at positions 2–3 (G7, G49) are swapped with red cards at 4–5 (R34, R50), resulting in green cards at 4–5 and red cards at 2–3.

3. **K3 (B)**: When blue cards are **split** (one in each half), swap the blue cards with the **green cards in the left half**.  
   - **Example**: Blue cards at positions 4 (B33) and 6 (B35) are swapped with green cards at positions 2–3 (G7, G49), resulting in blue cards at 2 and 6, green cards at 4 and 3.

### Unresolved Cases:
- **K3 (B)**: When blue cards are in the **right half** (e.g., both at 5–6), the rule is not explicitly tested in the trajectory. The evidence only covers split cases, so the rule for **BOTH_RIGHT** remains unverified.
- **K1 (G)**: When green cards are in the **right half**, the rule is not tested in the trajectory. The evidence only covers left-half cases.

### Evidence from Trajectory:
- **H14**: The sequence of key presses (K2 → K1 → K3 → K3) leads to the goal state, confirming that the rules apply consistently for the tested cases.  
- **Terminal Reward**: The goal is achieved within the budget, validating the correctness of the rules in this instance.

### Conclusion:
The rules for K1, K2, and K3 are supported by the trajectory for their respective cases. However, untested scenarios (e.g., K3 in the right half) require further evidence. The rules are applicable to the observed cases, and the skill is based on the provided trajectory.
