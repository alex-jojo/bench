---
name: state-prediction-tk11-h02
description: |
  Skill: Valve Action Rules from Trajectory H02
---

```markdown
### Skill: Valve Action Rules from Trajectory H02

**Observed Rules:**

1. **V3 (C-D comparison):**
   - **EQUAL (C=D):**  
     Decrease B by 1, increase C by 1, decrease D by 1 (e.g., step 1: [4,6,4,4] → [4,5,5,3]).
   - **HIGH (C > D):**  
     Decrease B by 1, decrease C by 1 (e.g., steps 2-3: [4,5,5,3] → [4,4,4,3]).
   - **LOW (C < D):**  
     Increase B by 1 (e.g., step 6: [5,1,3,5] → [5,2,3,5]).

2. **V2 (B-C comparison):**
   - **EQUAL (B=C):**  
     Increase A by 1, decrease B by 1, increase D by 1 (e.g., step 4: [4,3,3,3] → [5,2,3,4]).
   - **LOW (B < C):**  
     Decrease B by 1, increase D by 1 (e.g., step 5: [5,2,3,4] → [5,1,3,5]).

**Unresolved Cases:**
- V2 behavior when **B > C** (HIGH) is untested.
- V1 rules are unknown (no steps in this trajectory involved V1).

**Evidence:**
- Rules derived from trajectory H02 steps 1–6, where valve actions and level changes align with the above patterns.
- All changes preserve non-negative levels (e.g., step 4: B=3 → 2, D=3 → 4).
```
