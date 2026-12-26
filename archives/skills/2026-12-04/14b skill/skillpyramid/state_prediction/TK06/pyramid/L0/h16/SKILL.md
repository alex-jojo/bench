---
name: state-prediction-tk06-h16
description: |
  Provisional Skill for Valve Actions
---

```markdown
### Provisional Skill for Valve Actions

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - If **A < B (LOW)**, opening V1 decreases **A by 1**, leaves others unchanged.  
   - *Evidence:* Trajectory H16 Step 1: [3,5,8,8] → [2,5,8,8].

2. **V3 (C-D comparison):**  
   - If **C == D (EQUAL)**, opening V3 increases **A by 1**, leaves others unchanged.  
   - *Evidence:* Trajectory H16 Steps 2–4: [2,5,8,8] → [3,5,8,8] → [4,5,8,8] → [5,5,8,8].

**Unresolved Cases:**  
- V1 behavior for **A > B (HIGH)** or **A == B (EQUAL)** is untested.  
- V3 behavior for **C < D (LOW)** or **C > D (HIGH)** is untested.  
- V2 behavior for any comparison case is untested.

**Note:** The observed changes for V3 (affecting A) are counterintuitive but consistent with the trajectory data. These rules apply only to the specific comparisons and valve actions observed in H16.
```
