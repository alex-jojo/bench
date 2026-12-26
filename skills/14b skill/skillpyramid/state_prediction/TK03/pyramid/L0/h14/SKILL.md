---
name: state-prediction-tk03-h14
description: |
  Skill: Valve Action Rules from Trajectory H14
---

### Skill: Valve Action Rules from Trajectory H14

**Observed Rules:**
- **V1 (A-B):**  
  - **LOW (A < B):** `[0, +1, 0, -1]`  
    *Example:* Step 3: `[1,9,2,3]` → `[1,10,2,2]` (B+1, D-1).  

- **V2 (B-C):**  
  - **HIGH (B > C):** `[0, 0, 0, +1]`  
    *Example:* Step 1: `[2,9,3,2]` → `[2,9,3,3]` (D+1).  
    *Example:* Step 7: `[0,11,1,2]` → `[0,11,1,3]` (D+1).  

- **V3 (C-D):**  
  - **EQUAL (C = D):** `[-1, 0, -1, 0]`  
    *Example:* Step 2: `[2,9,3,3]` → `[1,9,2,3]` (A-1, C-1).  
    *Example:* Step 4: `[1,10,2,2]` → `[0,10,1,2]` (A-1, C-1).  
  - **LOW (C < D):** `[0, +1, +1, 0]`  
    *Example:* Step 5: `[0,10,1,2]` → `[0,11,2,2]` (B+1, C+1).  

**Unresolved Cases:**  
- **V1:** No observed cases for HIGH (A > B) or EQUAL (A = B).  
- **V2:** No observed cases for EQUAL (B = C) or LOW (B < C).  
- **V3:** No observed cases for HIGH (C > D).  

**Conclusion:**  
The trajectory confirms specific delta patterns for V1 (LOW), V2 (HIGH), and V3 (EQUAL/LOW). However, these rules cannot be generalized beyond the tested cases. Future tasks must verify untested scenarios (e.g., V3 in HIGH, V1 in EQUAL).  

**Trajectory Evidence:**  
- H14: Steps 1-7 validate the above rules.  
- Clamping to zero (e.g., A=0 in step 6) is handled automatically.
