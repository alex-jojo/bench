---
name: state-prediction-tk05-h11
description: |
  Skill: Valve Action Effects from Trajectory H11
---

### Skill: Valve Action Effects from Trajectory H11

**Observed Rules:**
- **V2 (B & C):**
  - **EQUAL (B = C):** A-1, B 0, C+1, D-1 (Step 1 of H11).
  - **LOW (B < C):** A+1, B 0, C+1, D 0 (Step 2 of H11).
- **V3 (C & D):**
  - **EQUAL (C = D):** D+1 (Step 3 of H11).
- **V1 (A & B):**
  - **HIGH (A > B):** A-1, B+1, D+1 (Step 4 of H11).

**Applicability:**
- These rules apply to the specific comparison states observed in H11. For example, V2’s EQUAL and LOW cases are confirmed by the trajectory’s steps, but other comparison states (e.g., HIGH for V2) are untested.

**Unresolved Cases:**
- **V2 (B & C):** No evidence for HIGH (B > C) or other valve-comparison interactions.
- **V3 (C & D):** Only EQUAL case observed; LOW (C < D) or HIGH (C > D) effects are untested.
- **V1 (A & B):** Only HIGH case observed; EQUAL (A = B) or LOW (A < B) effects are untested.

**Note:** The trajectory does not confirm whether these rules are universally applicable or context-dependent. Further testing is required to validate or refute these patterns.
