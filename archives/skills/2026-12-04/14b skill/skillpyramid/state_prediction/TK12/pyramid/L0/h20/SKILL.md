---
name: state-prediction-tk12-h20
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Established Rules from Trajectory H20:**

1. **V2 (B-C comparison):**  
   - **When B is LOW compared to C** (B < C):  
     - **Changes:** `[0, 0, +1, -1]` (C increases by 1, D decreases by 1).  
     - Observed in steps 1, 3, 4, 6, 7.  

2. **V3 (C-D comparison):**  
   - **When C is HIGH compared to D** (C > D):  
     - **Changes:** `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).  
     - Observed in steps 2, 5.  

3. **V1 (A-B comparison):**  
   - **When A is LOW compared to B** (A < B):  
     - **Changes:** `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).  
     - Observed in step 8.  

**Unresolved Cases:**  
- **V1:** Effects for **EQUAL** (A = B) or **HIGH** (A > B) comparisons are untested.  
- **V2:** Effects for **EQUAL** (B = C) or **HIGH** (B > C) comparisons are untested.  
- **V3:** Effects for **EQUAL** (C = D) or **LOW** (C < D) comparisons are untested.  

**Applicability:**  
The observed rules apply strictly to the comparison states seen in the trajectory. Other scenarios remain unconfirmed and require further testing. The trajectory’s failure to reach the goal does not invalidate these rules, as individual steps were executed correctly.  

**Cited Trajectory:**  
- **H20:** Steps 1–8 confirm the above rules for specific comparison cases.
