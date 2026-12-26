---
name: state-prediction-tk12-h08
description: |
  Skill: Valve Action Delta Rules from Trajectory H08
---

### Skill: Valve Action Delta Rules from Trajectory H08

**Supported Rules:**
1. **V1 (A-B comparison):**
   - **HIGH (A > B):** Delta = `[-1, 0, +1, -1]`  
     *(Observed in step 1 and 5 of H08)*
   - **EQUAL (A = B):** Delta = `[-1, 0, 0, 0]`  
     *(Observed in step 7 of H08)*

2. **V2 (B-C comparison):**
   - **LOW (B < C):** Delta = `[0, 0, +1, -1]`  
     *(Observed in steps 2 and 4 of H08)*

3. **V3 (C-D comparison):**
   - **HIGH (C > D):** Delta = `[0, +1, -1, 0]`  
     *(Observed in steps 3 and 6 of H08)*

**Applicability:**  
These deltas apply when the specified valve is opened **exactly once** and the comparison case matches the observed conditions in trajectory H08. For example, V1’s `[-1, 0, +1, -1]` delta is valid when A > B, and V2’s `[0, 0, +1, -1]` delta applies when B < C.

**Unresolved Cases:**  
- **V1 in LOW (A < B):** No evidence in H08.  
- **V2 in HIGH (B > C) or EQUAL (B = C):** Not tested.  
- **V3 in LOW (C < D) or EQUAL (C = D):** Not tested.  

**Trajectory Evidence:**  
- H08 confirms deltas for V1 (HIGH/EQUAL), V2 (LOW), and V3 (HIGH).  
- All changes are applied simultaneously, with levels clamped to zero if negative.  

**Note:** A single trajectory cannot establish universal rules. These deltas are specific to the observed conditions in H08 and may vary in other scenarios.
