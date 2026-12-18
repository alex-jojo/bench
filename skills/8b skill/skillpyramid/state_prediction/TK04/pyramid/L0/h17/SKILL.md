---
name: state-prediction-tk04-h17
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **Valve V2:**
  - **EQUAL (B = C):** Delta vector `[0, +1, +1, 0]` (B and C increase by 1).
  - **HIGH (B > C):** Delta vector `[1, -1, +1, 0]` (A increases by 1, B decreases by 1, C increases by 1).
- **Valve V1:**
  - **HIGH (A > B):** Delta vector `[1, 0, -1, +1]` (A increases by 1, C decreases by 1, D increases by 1).

**Unresolved Cases:**
- **Valve V2:** No data for **LOW (B < C)** comparison case.
- **Valve V1:** No data for **EQUAL (A = B)** or **LOW (A < B)** comparison cases.
- **Valve V3:** No data for any comparison case.

**Observations from Trajectory H17:**
- The trajectory uses V2 and V1, with V2 applied twice in EQUAL and once in HIGH, and V1 applied twice in HIGH. The delta vectors align with the rules above.
- The final state `[13, 3, 3, 11]` does not match the goal `[12, 3, 4, 11]`, leading to a reward of 0 (budget exhausted).

**Note:** The rules apply only to the observed cases. Unresolved cases may behave differently, requiring further experimentation.
