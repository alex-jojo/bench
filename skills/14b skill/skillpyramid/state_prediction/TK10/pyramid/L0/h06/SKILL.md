---
name: state-prediction-tk10-h06
description: |
  Skill: Valve Action Rules from Trajectory H06
---

### Skill: Valve Action Rules from Trajectory H06

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - **LOW (A < B):** `[0, -1, 0, +1]`  
     *Evidence:* Steps 1 and 5 (before: [6,9,6,6] → after: [6,8,6,7]; before: [7,8,5,5] → after: [7,7,5,6]).

2. **V3 (C-D comparison):**  
   - **LOW (C < D):** `[0, 0, 0, -1]`  
     *Evidence:* Step 2 (before: [6,8,6,7] → after: [6,8,6,6]).  
   - **HIGH (C > D):** `[0, +1, -1, 0]`  
     *Evidence:* Step 4 (before: [7,7,6,5] → after: [7,8,5,5]).

3. **V2 (B-C comparison):**  
   - **HIGH (B > C):** `[1, -1, 0, -1]`  
     *Evidence:* Step 3 (before: [6,8,6,6] → after: [7,7,6,5]).

**Unresolved Cases:**  
- **V1 HIGH (A > B)**, **V1 EQUAL (A = B)**, **V2 LOW (B < C)**, **V2 EQUAL (B = C)**, **V3 EQUAL (C = D)** are untested and remain possible.  
- No evidence rules out alternative behaviors for these cases.

**Applicability:**  
- The observed rules apply to the comparison cases and valves directly tested in H06.  
- Future tasks should verify these rules against new trajectories and test unobserved cases.  

**Cited Trajectory:** H06 (steps 1–5).
