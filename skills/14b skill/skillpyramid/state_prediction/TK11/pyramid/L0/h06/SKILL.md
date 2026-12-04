---
name: state-prediction-tk11-h06
description: |
  Skill: Valve Action Rules from Trajectory H06
---

### Skill: Valve Action Rules from Trajectory H06

**Supported Rules:**
- **V1 (A-B):** When **A is LOW** compared to B (A < B), the changes are:  
  - A: +1  
  - B: -1  
  - D: +1  
  *(Observed in step 4 of H06)*  

- **V2 (B-C):** When **B is HIGH** compared to C (B > C), the changes are:  
  - D: -1  
  *(Observed in steps 1 and 2 of H06)*  

- **V3 (C-D):** When **C is HIGH** compared to D (C > D), the changes are:  
  - B: -1  
  - C: -1  
  *(Observed in steps 3 and 5 of H06)*  

**Applicability:**  
These rules apply to the specific comparison cases observed in trajectory H06. Other cases (e.g., EQUAL or LOW for these valves, or other valves) are **untested** and **not ruled out** by this evidence.  

**Unresolved Cases:**  
- No data exists for V1 when A is EQUAL or HIGH compared to B.  
- No data exists for V2 when B is EQUAL or LOW compared to C.  
- No data exists for V3 when C is EQUAL or LOW compared to D.  

**Trajectory Evidence:**  
- **H06**: Steps 1–5 confirm the above rules for the observed comparisons.  
- **No conflicting evidence** found in the trajectory.  

**Note:** These rules are provisional and should be validated against additional trajectories.
