---
name: state-prediction-tk07-h07
description: |
  Skill: Valve Behavior from Trajectory H07
---

### Skill: Valve Behavior from Trajectory H07

**Observed Rules:**
- **V2 (B-C Valve):**
  - **LOW (B < C):**  
    Applies delta `[-1, +1, -1, 0]` to [A, B, C, D]. If A is 0, it remains 0 (clamped).  
    *Example:* Trajectory H07 steps 1–2 show this behavior.
  - **HIGH (B > C):**  
    Applies delta `[0, 0, -1, 0]`.  
    *Example:* Trajectory H07 step 6 confirms this when B=4, C=3.

- **V1 (A-B Valve):**  
  - **LOW (A < B):**  
    Applies delta `[0, -1, 0, 0]` (only B decreases by 1).  
    *Example:* Trajectory H07 steps 3–4 validate this.

**Unresolved Cases:**
- **V1 (EQUAL or HIGH):** Not tested in this trajectory.
- **V3 (C-D Valve):** No evidence in this trajectory.
- **V2 (EQUAL):** Not tested here.

**Conclusion:**  
Trajectory H07 confirms V2’s behavior in LOW and HIGH cases, and V1’s behavior in LOW. Other valve cases remain untested.
