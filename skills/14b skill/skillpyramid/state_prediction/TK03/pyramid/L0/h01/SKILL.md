---
name: state-prediction-tk03-h01
description: |
  Skill: Valve Action Rules from Trajectory H01
---

### Skill: Valve Action Rules from Trajectory H01

**Observed Rules:**
- **V1 (A-B):** When A is **LOW** compared to B (A < B), apply delta `[0, +1, 0, -1]` (B increases by 1, D decreases by 1).  
  - *Evidence:* Step 5 of H01: `[5,9,7,8]` → `[5,10,7,7]`.

- **V2 (B-C):**  
  - **EQUAL (B = C):** Apply delta `[-1, 0, -1, 0]` (A and C decrease by 1).  
    - *Evidence:* Step 1 of H01: `[8,8,8,7]` → `[7,8,7,7]`.  
  - **HIGH (B > C):** Apply delta `[0, 0, 0, +1]` (D increases by 1).  
    - *Evidence:* Step 3 of H01: `[6,8,6,7]` → `[6,8,6,8]`.

- **V3 (C-D):**  
  - **EQUAL (C = D):** Apply delta `[-1, 0, -1, 0]` (A and C decrease by 1).  
    - *Evidence:* Step 2 of H01: `[7,8,7,7]` → `[6,8,6,7]`.  
  - **LOW (C < D):** Apply delta `[-1, +1, +1, 0]` (A decreases by 1, B and C increase by 1).  
    - *Evidence:* Step 4 of H01: `[6,8,6,8]` → `[5,9,7,8]`.

**Unresolved Cases:**  
- V1 in **HIGH** (A > B) or **EQUAL** (A = B) scenarios.  
- V2 in **LOW** (B < C) scenarios.  
- V3 in **HIGH** (C > D) scenarios.  

**Applicability:**  
These rules are derived from trajectory H01 and apply to the observed comparison cases. Other cases remain untested and require further evidence.
