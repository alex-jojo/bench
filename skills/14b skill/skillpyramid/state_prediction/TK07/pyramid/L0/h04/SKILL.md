---
name: state-prediction-tk07-h04
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules from Trajectory H04:**
- **V1 (A-B):**  
  - *If A > B (HIGH):*  
    `delta = [0, -1, +1, 0]`  
    (B decreases by 1, C increases by 1; A and D unchanged).  
  - *If A < B (LOW):* Untested.  
  - *If A = B (EQUAL):* Untested.  

- **V2 (B-C):**  
  - *If B < C (LOW):*  
    `delta = [-1, +1, -1, 0]`  
    (A decreases by 1, B increases by 1, C decreases by 1; D unchanged).  
  - *If B > C (HIGH):*  
    `delta = [0, 0, -1, 0]`  
    (C decreases by 1; A, B, D unchanged).  
  - *If B = C (EQUAL):* Untested.  

- **V3 (C-D):**  
  - *If C > D (HIGH):*  
    `delta = [+1, -1, +1, 0]`  
    (A increases by 1, B decreases by 1, C increases by 1; D unchanged).  
  - *If C < D (LOW):* Untested.  
  - *If C = D (EQUAL):* Untested.  

**Unresolved Cases:**  
- All EQUAL comparison cases (A=B, B=C, C=D) are untested in this trajectory.  
- No evidence for V1 or V3 behavior when their respective comparisons are LOW or EQUAL.  

**Observations from H04:**  
- The trajectory confirms the delta rules for V1 (HIGH), V2 (LOW and HIGH), and V3 (HIGH).  
- These rules align with the observed transitions in steps 1, 2, 4, 5, 6, 7, and 8.  

**Application Note:**  
Use the supported rules for their respective comparison cases. Avoid assuming behavior for untested cases (e.g., EQUAL comparisons).
