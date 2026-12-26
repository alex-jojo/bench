---
name: state-prediction-tk09-h15
description: |
  Skill: Valve Action Rules from Trajectory H15
---

### Skill: Valve Action Rules from Trajectory H15

**Observed Rules:**
- **V1 (A-B):** When **A is LOW** compared to B (A < B), opening V1 decreases **B by 1** and **C by 1** (delta: `[0, -1, -1, 0]`).
- **V2 (B-C):** When **B is HIGH** compared to C (B > C), opening V2 increases **B by 1** and decreases **C by 1** (delta: `[0, +1, -1, 0]`).
- **V3 (C-D):** When **C is LOW** compared to D (C < D), opening V3 decreases **A by 1** and increases **D by 1** (delta: `[-1, 0, 0, +1]`).

**Applicability:**
- These rules are confirmed by **trajectory H15**, where the observed changes align with the deltas above in all tested cases.
- **Untested possibilities** include other comparison cases (e.g., EQUAL or reversed HIGH/LOW) for any valve, as well as unobserved valve-action combinations. For example, V1’s behavior when A > B or A = B is not determined here.

**Limitations:**
- A single trajectory cannot establish universal rules (e.g., "V1 always does X"). These are provisional and specific to the observed conditions in H15.
- The trajectory’s failure to reach the goal (reward=0) does not invalidate the rules, as correct steps (e.g., applying deltas) may still be part of the process.
