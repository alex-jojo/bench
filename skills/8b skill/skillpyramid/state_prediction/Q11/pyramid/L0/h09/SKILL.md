---
name: state-prediction-q11-h09
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Rules for K1 (Red):**
- **BOTH_LEFT**: No change (e.g., step 7: positions 2 and 3 remain unchanged).
- **BOTH_RIGHT**: No change (not observed in trajectory).
- **SPLIT**: Move the left card to the right half (e.g., step 5: position 1 → 2, position 6 remains).

**Rules for K2 (Green):**
- **BOTH_LEFT**: Move both cards to the right half (e.g., step 4: positions 1 and 2 → 2 and 3).
- **BOTH_RIGHT**: Move both cards to the left half (e.g., step 1: positions 4 and 6 → 3 and 5).
- **SPLIT**: Move the right card to the left half (e.g., step 4: position 6 → 5).

**Rules for K3 (Blue):**
- **BOTH_LEFT**: Move the left card to the right half (e.g., step 2: position 1 → 3).
- **BOTH_RIGHT**: Move the right card to the left half (e.g., step 6: position 5 → 6).
- **SPLIT**: Move the right card to the left half (e.g., step 2: position 4 → 3).

**Applicability:**
- These rules are derived from observed transitions in trajectory H09. For example, K2's action in step 1 (both right → left half) and step 4 (both left → right half) align with the rules. Similarly, K3's actions in steps 2 and 6 demonstrate splitting and moving cards between halves.

**Unresolved Cases:**
- **K1's BOTH_RIGHT**: Not tested in the trajectory. The rule assumes no change, but this requires further validation.
- **K2's SPLIT**: Only one instance observed (step 4), which aligns with moving the right card left. Additional cases would confirm consistency.

**Citations:**
- Trajectory H09 steps 1–7 demonstrate the rules for K1, K2, and K3. The terminal reward confirms the goal was achieved via these rules.
