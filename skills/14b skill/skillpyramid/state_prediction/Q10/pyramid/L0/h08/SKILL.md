---
name: state-prediction-q10-h08
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Supported Rules:**
- **K1 (G):**
  - **BOTH_LEFT** (both G cards in positions 1–3): Rearrange using `[6,1,2,3,4,5]` (Trajectory H08, step 4).
  - **SPLIT** (G cards in positions 1–3 and 4–6): Rearrange using `[3,2,1,4,5,6]` (Trajectory H08, step 6).
- **K2 (B):**
  - **SPLIT** (B cards in both halves): Rearrange using `[1,3,4,5,6,2]` (Trajectory H08, steps 2, 3, 5, 7).
- **K3 (R):**
  - **BOTH_RIGHT** (both R cards in positions 4–6): Rearrange using `[1,6,3,4,5,2]` (Trajectory H08, step 1).

**Applicability:**
- These rules apply when the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) matches the observed positions of the key’s color.
- **Unresolved Cases:** No evidence for K1 with BOTH_RIGHT, K2 with BOTH_LEFT/BOTH_RIGHT, or K3 with SPLIT. Alternative explanations exist for untested branches.

**Observations:**
- The terminal reward confirms success via these rules (Trajectory H08).
- Intermediate steps (e.g., K2 SPLIT swaps B cards across halves) align with the derived rules.
