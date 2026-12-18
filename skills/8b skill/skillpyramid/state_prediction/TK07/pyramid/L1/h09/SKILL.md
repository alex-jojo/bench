---
name: state-prediction-tk07-h09
description: |
  Skill: Valve Delta Rules from Trajectory H09 (reusing valve-delta-application)
---

### Skill: Valve Delta Rules from Trajectory H09

**Supported Rules:**
- **Valve V2**:
  - **EQUAL** (B = C): Use delta `[-1, 0, 0, +1]` (A-1, B-0, C-0, D+1).
  - **LOW** (B < C): Use delta `[-1, +1, -1, 0]` (A-1, B+1, C-1, D-0).
- **Valve V1**:
  - **HIGH** (A > B): Use delta `[0, -1, +1, 0]` (A-0, B-1, C+1, D-0).
- **Valve V3**:
  - **LOW** (C < D): Use delta `[0, -1, 0, 0]` (A-0, B-1, C-0, D-0).

**Applicability:**
- These rules are derived from observed transitions in trajectory H09. For example:
  - V2's EQUAL case (steps 1-2) and LOW case (steps 5, 8) show consistent deltas.
  - V1's HIGH case (step 3) and V3's LOW case (steps 4, 6, 7) match expected outcomes.

**Unresolved Cases:**
- **Valve V2's HIGH** (B > C) and **V1's LOW** (A < B) cases are untested in the provided data. Similarly, **V3's HIGH** (C > D) is not observed.
- Other comparison scenarios (e.g., V1's EQUAL or V3's EQUAL) are not addressed by the trajectory and require further validation.

**Evidence:**
- Trajectory H09's final state `[5,4,5,9]` aligns with the cumulative application of these rules, confirming their validity for the observed cases.

[reuse skill: valve-delta-application | when: valve-comparison-case-determined | provides: delta-vector-application]
