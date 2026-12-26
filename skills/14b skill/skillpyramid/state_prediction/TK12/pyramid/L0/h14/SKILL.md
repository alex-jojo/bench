---
name: state-prediction-tk12-h14
description: |
  Skill: Valve Action Rules from Trajectory H14
---

### Skill: Valve Action Rules from Trajectory H14

**Observed Rules:**
1. **V1 (A-B)**:
   - **EQUAL (A = B)**: `[A-1, B+0, C+0, D+0]`  
     *Evidence*: Step 1 (before [4,4,10,9] → after [3,4,10,9]).
   - **LOW (A < B)**: `[A-1, B+0, C+1, D+0]`  
     *Evidence*: Steps 3, 4, 6 (e.g., before [3,5,9,9] → after [2,5,10,9]).

2. **V3 (C-D)**:
   - **HIGH (C > D)**: `[A+0, B+1, C-1, D+0]`  
     *Evidence*: Step 2 (before [3,4,10,9] → after [3,5,9,9]).

3. **V2 (B-C)**:
   - **LOW (B < C)**: `[A+0, B+0, C+1, D-1]`  
     *Evidence*: Steps 5 and 7 (e.g., before [1,5,12,8] → after [1,5,13,7]).

**Unresolved Cases:**
- **V1**: No evidence for **HIGH (A > B)**.
- **V2**: No evidence for **EQUAL (B = C)** or **HIGH (B > C)**.
- **V3**: No evidence for **EQUAL (C = D)** or **LOW (C < D)**.

**Application Note:** These rules apply only to the comparison cases observed in H14. Other scenarios (e.g., V1 in HIGH, V3 in LOW) remain untested and may behave differently. Use the above patterns for matching conditions, but avoid assuming universal rules.
