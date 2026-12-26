---
name: state-prediction-tk11-h04
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Supported Rules from Trajectory H04:**
- **V1 (A-B):**
  - If **A is LOW** (A < B), increase A by 1 and decrease B by 1.
  - If **A is HIGH** (A > B), increase B by 1 (A remains unchanged).
- **V2 (B-C):**
  - If **B is LOW** (B < C), decrease B by 1 and increase C by 1.
- **V3 (C-D):**
  - If **C and D are EQUAL**, increase C by 1 and decrease D by 1.

**Unresolved Cases:**
- **V2** when B is HIGH (B > C) or EQUAL (B = C) is untested in this trajectory.
- **V3** when C is HIGH (C > D) or LOW (C < D) is untested (e.g., step 8 shows no change for C=6, D=8, which may indicate a rule or data inconsistency).

**Evidence:**
- Trajectory H04 confirms the above rules via observed transitions (steps 1, 2, 3, 4, 5, 6, 7, 8). 
- Step 7 (V2, B=4 < C=6 → B=3, C=6, D=8) introduces an inconsistency (D changes despite V2 only affecting B and C). This may reflect a data error or untested behavior. 

**Note:** These rules apply to the specific comparisons and valve actions observed in H04. Other scenarios (e.g., V2 when B ≥ C) remain untested and require further evidence.
