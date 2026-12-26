---
name: state-prediction-tk01-h11
description: |
  Skill: Valve Effects from Trajectory H11
---

```markdown
# Skill: Valve Effects from Trajectory H11

**Supported Rules:**
- **V1 (A and B):**
  - **EQUAL** (A == B): B increases by 1 (observed in step 2).
  - **LOW** (A < B): A decreases by 1, B increases by 1 (observed in step 3).
  - **HIGH** (A > B): Untested (no data in trajectory).
- **V2 (B and C):**
  - **HIGH** (B > C): B increases by 1 (observed in steps 4 and 5).
  - **EQUAL** or **LOW** (B == C or B < C): Untested (no data in trajectory).
- **V3 (C and D):**
  - **EQUAL** (C == D): D increases by 1 (observed in step 1).
  - **LOW** (C < D): C decreases by 1, D increases by 1 (observed in step 6).
  - **HIGH** (C > D): Untested (no data in trajectory).

**Unresolved Cases:**
- V2's behavior when B == C or B < C (untested).
- V3's behavior when C > D (untested).
- V1's behavior when A > B (untested).

**Evidence from Trajectory H11:**
- Steps 1, 2, 3, 4, 5, 6 confirm the rules for V1, V2, and V3 in specific comparison cases.
- The reward of 0 indicates the goal [1,6,0,7] was not reached, but steps were executed correctly per the rules.
```
