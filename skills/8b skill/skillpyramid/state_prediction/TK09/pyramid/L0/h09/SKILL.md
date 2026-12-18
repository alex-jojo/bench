---
name: state-prediction-tk09-h09
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** Delta = [0, -1, 0, 0] (B decreases by 1).
  - **EQUAL (A = B):** Delta = [0, 0, 0, 0].
  - **HIGH (A > B):** Delta = [0, +1, 0, 0] (B increases by 1).

- **V2 (B and C):**
  - **HIGH (B > C):** Delta = [0, +1, -1, 0] (B increases, C decreases).
  - **EQUAL (B = C):** Delta = [0, 0, 0, 0].
  - **LOW (B < C):** Delta = [0, -1, +1, 0] (B decreases, C increases).

- **V3 (C and D):**
  - **LOW (C < D):** Delta = [0, 0, 0, +1] (D increases by 1).
  - **EQUAL (C = D):** Delta = [0, 0, 0, 0].
  - **HIGH (C > D):** Delta = [0, 0, -1, 0] (C decreases by 1).

**Applicability:**
- The rules are derived from consistent changes in the trajectory (e.g., V2's HIGH case in steps 3 and 4, V3's LOW case in steps 1, 2, 5, 6). 
- **Unresolved Case:** In step 7 (V1 opened in LOW case), the after state shows C decreasing by 1, which is not explained by the rules (V1 only affects A and B). This suggests an untested possibility of an error in the trajectory data or an unaccounted rule. 

**Observations:**
- **Trajectory H09** confirms the rules for V2 and V3 in HIGH/LOW cases. 
- **Step 7** introduces an inconsistency, but the rules for V1 in LOW case (B decreases) are valid for other steps. 

**Conclusion:**
The rules are valid for most steps, but step 7’s unexplained C change highlights a potential data inconsistency. The rules apply to all four tanks via delta vectors, with non-connected tanks receiving 0 changes.
