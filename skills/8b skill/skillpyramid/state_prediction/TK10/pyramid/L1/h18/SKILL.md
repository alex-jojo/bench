---
name: state-prediction-tk10-h18
description: |
  Skill: Valve Delta Rules from Trajectory H18 with Delta Vector Reuse
---

### Skill: Valve Delta Rules from Trajectory H18

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** Delta vector `[0, -1, 0, +1]` (observed in steps 2 and 5).
- **V2 (B and C):**
  - **EQUAL (B = C):** Delta vector `[0, -1, 0, +1]` (observed in steps 1 and 6).
- **V3 (C and D):**
  - **HIGH (C > D):** Delta vector `[0, +1, -1, 0]` (observed in step 3).
  - **EQUAL (C = D):** Delta vector `[1, 1, 0, -1]` (observed in step 4).

**Unresolved Cases:**
- **V1 (A and B):** No data for **HIGH (A > B)** or **EQUAL (A = B)**.
- **V2 (B and C):** No data for **LOW (B < C)** or **HIGH (B > C)**.
- **V3 (C and D):** No data for **LOW (C < D)**.

**Observations:**
- [reuse skill: delta-vector-application | when: valve and comparison case determined | provides: delta vector application]
- The trajectory confirms that opening a valve applies a delta vector to **all four tanks**, not just the connected ones. For example, V2's EQUAL case affects **D** (+1), and V3's EQUAL case affects **A** and **B** (+1 each).
- The delta vectors are consistent across multiple steps for the same valve and comparison case (e.g., V2's EQUAL case in steps 1 and 6).
- The reward of 0 indicates the task failed within the budget, but the rules are validated by the observed state transitions.

**Untested Possibilities:**
- The rules for **V1 HIGH**, **V2 LOW/HIGH**, and **V3 LOW** remain untested. These cases could have different delta vectors not inferred from the given trajectory.
