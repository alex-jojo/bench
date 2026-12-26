---
name: state-prediction-tk01-h08
description: |
  Skill: Valve Operation Rules from Trajectory H08
---

### Skill: Valve Operation Rules from Trajectory H08

**Observed Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** Increase A and C by 1.  
    *Evidence:* Step 5 (before [2,0,5,5] → after [3,0,6,5]).  
- **V2 (B-C):**  
  - **EQUAL (B = C):** Increase C by 1.  
    *Evidence:* Step 2 (before [2,2,2,7] → after [2,2,3,7]).  
  - **LOW (B < C):** Decrease B by 1, increase C by 1, decrease D by 1.  
    *Evidence:* Steps 3–4 (before [2,2,3,7] → [2,1,4,6] and [2,1,4,6] → [2,0,5,5]).  
- **V3 (C-D):**  
  - **LOW (C < D):** Decrease A and C by 1, increase D by 1.  
    *Evidence:* Step 1 (before [3,2,3,6] → after [2,2,2,7]).  
  - **HIGH (C > D):** Increase A and C by 1.  
    *Evidence:* Step 6 (before [3,0,6,5] → after [4,0,7,5]).  

**Unresolved Cases:**  
- V1's **EQUAL (A = B)** and **LOW (A < B)** cases are untested.  
- V2's **HIGH (B > C)** case is untested.  
- V3's **EQUAL (C = D)** case is untested.  

**Conclusion:**  
The trajectory confirms the rules for the tested comparison cases. Other cases remain unverified and require further observations.
