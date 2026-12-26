---
name: state-prediction-tk03-h19
description: |
  Skill: Valve Action Rules from Trajectory H19
---

### Skill: Valve Action Rules from Trajectory H19

**Supported Rules:**  
- **V2 (B-C comparison):**  
  - **EQUAL (B == C):** `[-1, 0, -1, 0]` (Observed in step 1 of H19).  
  - **HIGH (B > C):** `[0, 0, 0, +1]` (Observed in steps 3–4 of H19).  

- **V3 (C-D comparison):**  
  - **EQUAL (C == D):** `[-1, 0, -1, 0]` (Observed in step 2 of H19).  
  - **LOW (C < D):** `[-1, +1, +1, 0]` (Observed in step 5 of H19).  

- **V1 (A-B comparison):**  
  - **LOW (A < B):** `[0, +1, 0, -1]` (Observed in step 7 of H19).  

**Unresolved Cases:**  
- No evidence for **V1** when A == B or A > B.  
- No evidence for **V2** when B < C (LOW).  
- No evidence for **V3** when C > D (HIGH).  

**Trajectory Evidence:**  
- All rules above are derived from changes in **H19**.  
- Unlisted cases remain untested and cannot be ruled out.
