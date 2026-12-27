---
name: state-prediction-tk01-h02
description: |
  The skill is derived from the trajectory's steps, where each valve's delta vector is determined by the comparison case.
---

The skill is derived from the trajectory's steps, where each valve's delta vector is determined by the comparison case. 

**Supported Rules:**
- **V1 (A-B comparison):**  
  - **EQUAL (A = B):** Delta `[0, +1, 0, 0]` (B increases by 1).  
  - **HIGH (A > B):** Delta `[1, 0, +1, 0]` (A and C increase by 1).  
- **V2 (B-C comparison):**  
  - **LOW (B < C):** Delta `[0, -1, +1, -1]` (B decreases by 1, C increases by 1, D decreases by 1).  
- **V3 (C-D comparison):**  
  - **HIGH (C > D):** Delta `[1, 0, +1, 0]` (A and C increase by 1).  

**Applicability:**  
- Rules are validated for the specific comparison cases observed in the trajectory.  
- **Unresolved Cases:**  
  - V1 in **LOW (A < B)**.  
  - V2 in **HIGH (B > C)** or **EQUAL (B = C)**.  
  - V3 in **EQUAL (C = D)**.  

**Untested Possibilities:**  
- The delta for V3 in **EQUAL (C = D)** is not observed.  
- The delta for V2 in **HIGH (B > C)** is untested.  
- The delta for V1 in **LOW (A < B)** is untested.  

**Conclusion:**  
The rules are supported by the trajectory's steps, but other comparison cases remain unverified. The delta vectors are applied simultaneously to all four tanks, regardless of valve assignments.
