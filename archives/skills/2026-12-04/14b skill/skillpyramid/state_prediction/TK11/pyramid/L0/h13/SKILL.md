---
name: state-prediction-tk11-h13
description: |
  Provisional Skill for Valve V3
---

### Provisional Skill for Valve V3

**Observed Rules from Trajectory H13:**
- **When V3 opens and C > D (HIGH):**  
  - B decreases by 1  
  - C decreases by 1  
  - A and D remain unchanged  

- **When V3 opens and C == D (EQUAL):**  
  - B decreases by 1  
  - C increases by 1  
  - D decreases by 1  
  - A remains unchanged  

**Untested Possibility:**  
- The effect of V3 when **C < D (LOW)** is not observed in this trajectory.  

**Evidence from H13:**  
- Steps 1–2 (C > D): Confirmed the HIGH-case changes (B-1, C-1).  
- Steps 3 and 6 (C == D): Confirmed the EQUAL-case changes (B-1, C+1, D-1).  
- No steps tested the LOW case (C < D).  

**Applicability:**  
- These rules apply to V3 based on comparisons between C and D.  
- Changes to A are always 0 for V3.  

**Unresolved Cases:**  
- The LOW case (C < D) for V3 remains untested and requires further observation.
