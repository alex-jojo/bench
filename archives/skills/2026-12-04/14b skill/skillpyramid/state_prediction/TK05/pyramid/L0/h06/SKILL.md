---
name: state-prediction-tk05-h06
description: |
  **Skill: Valve Action Patterns Based on Comparison**
---

**Skill: Valve Action Patterns Based on Comparison**

- **V2 (B-C):**  
  - If **B = C** (EQUAL), then **A-1, C+1, D-1** (Observed in H06 step 2).  
  - If **B < C** (LOW), then **A+1, C+1, D 0** (Observed in H06 steps 3 and 5).  
  - *Untested:* B > C (HIGH) case.  

- **V1 (A-B):**  
  - If **A < B** (LOW), then **A-1, C+1, D 0** (Observed in H06 step 4).  
  - *Untested:* A = B (EQUAL) or A > B (HIGH) cases.  

- **V3 (C-D):**  
  - If **C > D** (HIGH), then **B-1, D-1** (Observed in H06 step 1).  
  - *Untested:* C = D (EQUAL) or C < D (LOW) cases.  

This skill captures the tested rules from trajectory H06, distinguishing supported patterns from untested possibilities.
