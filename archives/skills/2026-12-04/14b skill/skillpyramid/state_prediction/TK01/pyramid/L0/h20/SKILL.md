---
name: state-prediction-tk01-h20
description: |
  Skill: Valve Effect Patterns from Trajectory H20
---

### Skill: Valve Effect Patterns from Trajectory H20

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - When **A is HIGH** compared to B (e.g., A=8, B=6), opening V1 increases A and C by 1, leaving B and D unchanged: `[+1, 0, +1, 0]`.

2. **V2 (B-C comparison):**  
   - When **B is LOW** compared to C (e.g., B=7, C=9), opening V2 decreases B by 1, increases C by 1, and decreases D by 1, leaving A unchanged: `[0, -1, +1, -1]`.

3. **V3 (C-D comparison):**  
   - When **C is HIGH** compared to D (e.g., C=10, D=9), opening V3 increases A and C by 1, leaving B and D unchanged: `[+1, 0, +1, 0]`.

**Applicability:**  
These rules apply to the observed comparisons in trajectory H20. The changes are consistent across multiple steps for each valve and comparison case.

**Unresolved Cases:**  
- No evidence exists for **V1 when A is EQUAL or LOW** to B, **V2 when B is EQUAL or HIGH** to C, or **V3 when C is EQUAL or LOW** to D. These scenarios remain untested and cannot be ruled out.  

**Citations:**  
- Trajectory H20 steps confirm the above rules for comparisons:  
  - V1 (A HIGH): Steps 3, 4, 8.  
  - V2 (B LOW): Steps 1, 6.  
  - V3 (C HIGH): Steps 2, 4, 5, 7, 8.  

**Note:** The skill reflects confirmed patterns but avoids overgeneralization beyond the observed comparisons.
