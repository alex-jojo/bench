---
name: state-prediction-tk09-h07
description: |
  Skill: Valve Delta Rules for Observed Cases
---

### Skill: Valve Delta Rules for Observed Cases

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL (A == B):** Delta = [0, 0, -1, 0] (C decreases by 1).
- **V2 (B-C):**
  - **LOW (B < C):** Delta = [0, 0, 0, +1] (D increases by 1).
- **V3 (C-D):**
  - **EQUAL (C == D):** Delta = [-1, -1, +1, 0] (A and B decrease by 1, C increases by 1).

**Applicability:**
- These rules are derived from the trajectory **H07**, where the specified valves and comparison cases were observed. For example, V3's EQUAL case was triggered in steps 1 and 3, leading to consistent deltas. V2's LOW case was triggered in steps 2, 4, and 5, with identical deltas. V1's EQUAL case was triggered in step 6.

**Unresolved Cases:**
- **Other comparison cases** for each valve (e.g., V1's HIGH or LOW, V2's EQUAL or HIGH, V3's HIGH or LOW) are **not tested** in the provided trajectory. Thus, their deltas remain **unconfirmed** and could vary. For instance, opening V1 when A > B might involve different tank changes, but this is not observed here.

**Observations:**
- The trajectory **H07** successfully reached the goal with a reward of 1, confirming that the observed rules are valid for the given steps. However, the rules do not generalize to all possible scenarios. For example, the delta for V1 in the EQUAL case affects tank C, which is unrelated to its assigned tanks (A and B), suggesting potential hidden logic or exceptions. 

**Note:** This skill applies only to the specific cases observed in the provided trajectory. Other scenarios may require additional data to refine the rules.
