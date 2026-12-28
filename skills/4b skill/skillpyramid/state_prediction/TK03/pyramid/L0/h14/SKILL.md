---
name: state-prediction-tk03-h14
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the trajectory, the following rules are supported for valve operations:

1. **V1 (A, B):**  
   - **Comparison: LOW (A < B)** → Delta: `[0, +1, 0, 0]`  
     *Applies when A < B. B increases by 1, others unchanged.*

2. **V2 (B, C):**  
   - **Comparison: HIGH (B > C)** → Delta: `[0, 0, 0, 0]`  
     *Applies when B > C. No changes to B or C, but D is unaffected in this case.*

3. **V3 (C, D):**  
   - **Comparison: EQUAL (C = D)** → Delta: `[0, 0, -1, 0]`  
     *Applies when C = D. C decreases by 1, D unchanged.*  
   - **Comparison: LOW (C < D)** → Delta: `[0, 0, +1, 0]`  
     *Applies when C < D. C increases by 1, D unchanged.*

**Unverified Cases:**  
- **V2** in **EQUAL** or **LOW** comparisons (no evidence in trajectory).  
- **V3** in **HIGH** comparisons (no evidence in trajectory).  
- **V1** in **EQUAL** or **HIGH** comparisons (no evidence in trajectory).  

**Evidence from Trajectory (H14):**  
- Steps 2, 4, 5, 6 confirm V3’s behavior for EQUAL and LOW.  
- Step 3 confirms V1’s behavior for LOW.  
- Steps 1 and 7 confirm V2’s behavior for HIGH.  

**Unresolved Possibilities:**  
- V2’s rules for EQUAL/LOW remain untested.  
- V3’s rules for HIGH and V1’s rules for other comparisons are unconfirmed.  

This skill reflects observed patterns but acknowledges gaps in the evidence.
