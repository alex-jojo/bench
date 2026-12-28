---
name: state-prediction-tk07-h16
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory H16, the following rules are supported:  

1. **V1 (A/B):**  
   - **Comparison: LOW (A < B)** → Delta: `[0, -1, 0, 0]`  
     *Applies to steps 2 and 3 (before: [6,9,7,9] → after: [6,8,7,9]; before: [6,8,7,9] → after: [6,7,7,9]).*  

2. **V2 (B/C):**  
   - **Comparison: HIGH (B > C)** → Delta: `[0, 0, -1, 0]`  
     *Applies to step 1 (before: [6,9,8,9] → after: [6,9,7,9]).*  
   - **Comparison: EQUAL (B = C)** → Delta: `[-1, 0, 0, +1]`  
     *Applies to step 4 (before: [6,7,7,9] → after: [5,7,7,10]).*  

**Unresolved Cases:**  
- **V1** in **HIGH (A > B)** or **EQUAL (A = B)** cases (no evidence in H16).  
- **V3 (C/D)** (no steps in H16).  
- **V2** in **LOW (B < C)** cases (no evidence in H16).  

**Evidence Rules Out:**  
- **V2** in **HIGH** case does not affect D (confirmed by step 1).  
- **V2** in **EQUAL** case does not affect B/C (confirmed by step 4).  

**Notes:**  
- The delta vectors are applied simultaneously to all tanks, even if the valve is assigned to only two.  
- Trajectory H16 provides no data for V1 in HIGH/EQUAL or V3, leaving these cases untested.
