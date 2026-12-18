---
name: state-prediction-tk04-h03
description: |
  Skill: Valve Delta Rules Based on Comparison Cases
---

### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
- **V1 (A & B):**
  - **HIGH (A > B):** `[+1, 0, -1, +1]`  
    *Example:* Trajectory H03, Step 1: A increases by 1, C decreases by 1, D increases by 1.
- **V2 (B & C):**
  - **HIGH (B > C):** `[+1, -1, +1, 0]`  
    *Example:* Trajectory H03, Step 7: B decreases by 1, C increases by 1, A increases by 1.
- **V3 (C & D):**
  - **LOW (C < D):** `[+1, 0, +1, -1]`  
    *Example:* Trajectory H03, Steps 2, 4, 5: C increases by 1, D decreases by 1, A increases by 1.

**Unresolved Cases:**
- **V1 (EQUAL or LOW):** No data in the trajectory to determine deltas for these cases.
- **V2 (EQUAL or LOW):** No data to determine deltas for these cases.
- **V3 (HIGH or EQUAL):** No data to determine deltas for these cases.

**Observations:**
- The trajectory confirms that opening a valve applies a fixed delta vector to all four tanks based on the comparison case of its assigned tanks.
- All changes are applied simultaneously, and levels are clamped to zero if negative.
- The rules are consistent across steps where the same valve and comparison case are used. 

**Note:** This skill is limited to the cases observed in the provided trajectory. Other comparison cases for any valve remain untested and could have different delta vectors.
