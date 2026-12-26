---
name: state-prediction-tk12-h04
description: |
  Skill: Valve Action Rules from Observed Trajectory H04
---

### Skill: Valve Action Rules from Observed Trajectory H04

**Observed Rules:**
- **V1 (A-B comparison):**  
  - **LOW (A < B):** `[ -1, 0, +1, 0 ]`  
    *Example:* Step 2 (before [7,8,10,7] → after [6,8,11,7]) and Step 6 (before [6,8,14,4] → after [5,8,15,4]).  
    A decreases by 1, C increases by 1.  

- **V2 (B-C comparison):**  
  - **LOW (B < C):** `[ 0, 0, +1, -1 ]`  
    *Example:* Steps 3–5 (e.g., before [6,8,11,7] → after [6,8,12,6]).  
    C increases by 1, D decreases by 1.  

- **V3 (C-D comparison):**  
  - **HIGH (C > D):** `[ 0, +1, -1, 0 ]`  
    *Example:* Steps 1, 7, 8 (e.g., before [7,7,11,7] → after [7,8,10,7]).  
    B increases by 1, C decreases by 1.  

**Unresolved Cases:**  
- **V1 (EQUAL, HIGH):** No observed cases where A = B or A > B.  
- **V2 (EQUAL, HIGH):** No observed cases where B = C or B > C.  
- **V3 (EQUAL, LOW):** No observed cases where C = D or C < D.  

**Trajectory Evidence:**  
- Trajectory H04 successfully reached the goal `[5,10,13,4]` using the above rules.  
- All observed steps align with the inferred change vectors.  

**Note:** These rules apply to the observed cases but cannot generalize to untested scenarios (e.g., EQUAL or reversed comparisons). Alternative explanations for untested cases remain possible.
