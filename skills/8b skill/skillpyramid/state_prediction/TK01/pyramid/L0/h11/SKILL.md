---
name: state-prediction-tk01-h11
description: |
  Skill: Valve Delta Rules from Trajectory H11
---

### Skill: Valve Delta Rules from Trajectory H11

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL (A = B):** Delta vector `[0, +1, 0, 0]` (e.g., step 2: [3,3,2,3] → [3,4,2,3]).
  - **LOW (A < B):** Delta vector `[-1, +1, -1, 0]` (e.g., step 3: [3,4,2,3] → [2,5,1,3]).
- **V2 (B-C):**
  - **HIGH (B > C):** Delta vector `[0, +1, 0, +1]` (e.g., step 4: [2,5,1,3] → [2,6,1,4]).
- **V3 (C-D):**
  - **EQUAL (C = D):** Delta vector `[0, 0, 0, +1]` (e.g., step 1: [3,3,2,2] → [3,3,2,3]).
  - **LOW (C < D):** Delta vector `[-1, 0, -1, +1]` (e.g., step 6: [2,7,1,5] → [1,7,0,6]).

**Unresolved Cases:**
- **V1 (A > B):** No evidence for HIGH comparison.
- **V2 (B = C or B < C):** No evidence for EQUAL or LOW comparisons.
- **V3 (C > D):** No evidence for HIGH comparison.

**Observations:**
- The trajectory confirms delta vectors for specific cases but does not test all possible comparison scenarios. For example, V1's HIGH case (A > B) and V2/V3's remaining comparison types remain untested. These could have different delta vectors, but the current evidence does not rule them out.
