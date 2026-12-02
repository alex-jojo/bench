---
name: state-prediction-tk09-h13
description: |
  **Skill Output:**
---

**Skill Output:**

The trajectory establishes the following rules for valve effects based on tank comparisons:

1. **V1 (A & B):**  
   - When **A > B (HIGH)**, **B decreases by 1** (A remains unchanged).  
   - **Example:** Before [8,6,3,3] → After [8,5,4,4].  

2. **V2 (B & C):**  
   - When **B > C (HIGH)**, **B increases by 1** and **C decreases by 1**.  
   - **Example:** Before [8,5,4,4] → After [8,6,3,5]; Before [8,6,3,5] → After [8,7,2,6].  
   - **Conflict:** In step 5 (before [7,7,1,8]), B > C (HIGH), but C remains 1 (not decreased). This inconsistency suggests an untested possibility (e.g., C is capped at 0 or the rule applies only when C > 0).  

3. **V3 (C & D):**  
   - When **C < D (LOW)**, **D increases by 1** (C remains unchanged).  
   - **Example:** Before [8,7,2,6] → After [7,7,2,7]; Before [7,8,1,8] → After [6,8,1,9].  

**Unresolved Cases:**  
- The inconsistent behavior of V2 in step 5 (C remains 1 despite B > C) indicates an untested possibility (e.g., C cannot decrease below 0).  
- The trajectory does not include cases where comparisons are **EQUAL** (e.g., A = B, B = C, or C = D), so rules for these scenarios remain unverified.  

**Applicability:**  
- Rules for V1 and V3 are fully supported by the trajectory.  
- V2’s rule is partially supported, with an exception in step 5.  

**Citation:** Trajectory IDs H13, steps 1–6.
