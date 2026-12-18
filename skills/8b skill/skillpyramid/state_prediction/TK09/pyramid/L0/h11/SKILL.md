---
name: state-prediction-tk09-h11
description: |
  Skill: Valve Delta Rules from Trajectory H11
---

### Skill: Valve Delta Rules from Trajectory H11

**Supported Rules:**
- **V2 (B and C):**
  - **EQUAL (B = C):** Delta vector `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).
  - **LOW (B < C):** Delta vector `[0, 0, 0, +1]` (D increases by 1).
- **V3 (C and D):**
  - **LOW (C < D):** Delta vector `[-1, 0, 0, +1]` (A decreases by 1, D increases by 1).
- **V1 (A and B):**
  - **EQUAL (A = B):** Delta vector `[0, 0, 0, 0]` (no change).

**Unresolved Cases:**
- **V2 (HIGH):** No data provided to infer delta vector.
- **V3 (EQUAL or HIGH):** No data provided.
- **V1 (HIGH or LOW):** No data provided.

**Observations:**
- The delta vectors apply to all four tanks simultaneously, even if the valve affects only two tanks. For example, opening V2 in EQUAL case reduces A and increases C, despite the valve connecting B and C.
- The trajectory H11 exhausts the budget (reward 0), but individual steps (e.g., V2 in LOW case) show consistent delta vectors, validating their rules.

**Note:** These rules are specific to the observed cases in H11. Other scenarios (e.g., V2 in HIGH) remain untested and require further evidence.
