---
name: state-prediction-q07-h09
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**

- **K1 (B):**
  - **SPLIT** (one B in positions 1-3, one in 4-6): Rotate positions 3 → 4 → 5 → 6 → 3 (observed in step 2 of H09).
  - **BOTH_RIGHT** (both B in 4-6): Swap positions 2 and 4 (observed in step 4 of H09).

- **K2 (R):**
  - **SPLIT** (one R in 1-3, one in 4-6): Move the R in the first half to position 2 and the R in the second half to position 5 (observed in steps 3 and 5 of H09).

- **K3 (G):**
  - **SPLIT** (one G in 1-3, one in 4-6): Swap positions 3 and 6 (observed in step 1 of H09).

**Applicability:**
- These rules apply to the specific branches (SPLIT, BOTH_LEFT, BOTH_RIGHT) based on the positions of the inspected color's cards.
- **Unresolved Cases:** No evidence for K1/BOTH_LEFT or K2/BOTH_LEFT rules in this trajectory. No K3/BOTH_LEFT or K3/BOTH_RIGHT scenarios observed.

**Evidence:**
- Trajectory H09 steps 1–5 confirm the above rules for K1 (B), K2 (R), and K3 (G) under SPLIT and BOTH_RIGHT conditions.
- Terminal reward of 1 in H09 validates successful application of these rules to reach the goal.
