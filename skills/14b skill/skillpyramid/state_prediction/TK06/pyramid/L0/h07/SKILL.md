---
name: state-prediction-tk06-h07
description: |
  Skill: Valve Action Rules from Trajectory H07
---

### Skill: Valve Action Rules from Trajectory H07

**Supported Rules:**
- **V1 (A-B):**  
  - **EQUAL** (A = B): `[0, -1, -1, 0]` (observed in step 1).  
  - **HIGH** (A > B): `[1, 0, -1, 1]` (observed in step 3).  
- **V2 (B-C):**  
  - **EQUAL** (B = C): `[1, 0, 0, 0]` (observed in step 2).  
  - **HIGH** (B > C): `[0, 0, +1, -1]` (observed in step 5).  
- **V3 (C-D):**  
  - **LOW** (C < D): `[0, +1, 0, -1]` (observed in steps 4 and 6).  

**Unresolved Cases:**  
- **V1** when **LOW** (A < B) and **V2** when **LOW** (B < C) are untested.  
- **V3** when **EQUAL** (C = D) or **HIGH** (C > D) are untested.  

**Observations:**  
Trajectory H07 confirms the rules above via step-by-step transitions. For example, opening **V1** when A = B reduces B and C by 1 (step 1), while opening **V2** when B = C increases A by 1 (step 2).  

**Limitations:**  
No evidence rules out alternative deltas for untested comparison cases (e.g., V1 on LOW). Always/never claims cannot be made without further data.  

**Applicability:**  
Use these deltas for the observed comparison cases. For untested cases, apply caution or gather additional evidence.
