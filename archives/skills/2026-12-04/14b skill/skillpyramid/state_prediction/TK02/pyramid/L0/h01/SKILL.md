---
name: state-prediction-tk02-h01
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H01:**

1. **V1 (A-B):**
   - **HIGH (A > B):** `[A-1, B+0, C-1, D+1]`  
     *(Observed in step 2: [9,8,11,9] → [8,8,10,10])*  
   - **EQUAL (A = B):** `[A+1, B+0, C+0, D-1]`  
     *(Observed in step 4: [7,7,11,10] → [8,7,11,9])*  

2. **V2 (B-C):**
   - **LOW (B < C):** `[A-1, B+1, C+0, D+1]`  
     *(Observed in step 1: [10,7,11,8] → [9,8,11,9])*  

3. **V3 (C-D):**
   - **EQUAL (C = D):** `[A-1, B-1, C+1, D+0]`  
     *(Observed in step 3: [8,8,10,10] → [7,7,11,10])*  
   - **HIGH (C > D):** `[A+0, B+0, C+1, D+0]`  
     *(Observed in step 5: [8,7,11,9] → [8,7,12,9])*  

**Untested Possibilities:**  
- V1's **LOW (A < B)** case.  
- V2's **HIGH (B > C)** and **EQUAL (B = C)** cases.  
- V3's **LOW (C < D)** case.  

**Evidence Rules Out:**  
No cases are ruled out; all untested scenarios remain plausible.  

**Applicability:**  
These rules apply to the observed comparisons in the trajectory. Unobserved cases require further testing.  

**Trajectory ID:** H01  
**Observations:** Confirm the above changes for the specified valve-comparison pairs.
