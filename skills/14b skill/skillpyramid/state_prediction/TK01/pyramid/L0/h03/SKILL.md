---
name: state-prediction-tk01-h03
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A-B):**
   - **EQUAL (A = B):** `[A:0, B:+1, C:0, D:0]`  
     *Observed in step 3 (before: [6,6,8,3] → after: [6,7,8,3]).*
   - **HIGH (A > B):** `[A:+1, B:0, C:+1, D:0]`  
     *Observed in step 6 (before: [7,6,10,2] → after: [8,6,11,2]).*

2. **V2 (B-C):**
   - **EQUAL (B = C):** `[A:0, B:0, C:+1, D:0]`  
     *Observed in step 1 (before: [5,6,6,3] → after: [5,6,7,3]).*
   - **LOW (B < C):** `[A:0, B:-1, C:+1, D:-1]`  
     *Observed in step 4 (before: [6,7,8,3] → after: [6,6,9,2]).*

3. **V3 (C-D):**
   - **HIGH (C > D):** `[A:+1, B:0, C:+1, D:0]`  
     *Observed in steps 2 and 5 (before: [5,6,7,3] → after: [6,6,8,3]; before: [6,6,9,2] → after: [7,6,10,2]).*

**Unresolved Cases:**
- **V1 (A-B):** No evidence for **LOW (B > A)**.
- **V2 (B-C):** No evidence for **HIGH (B > C)**.
- **V3 (C-D):** No evidence for **EQUAL (C = D)** or **LOW (C < D)**.

**Trajectory Context:**  
- **H03** confirms the above rules for tested conditions.  
- Other scenarios (e.g., V1 when B > A) remain untested and are not ruled out.  

This skill applies to future tasks in the same instance.
