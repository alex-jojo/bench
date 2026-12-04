---
name: state-prediction-tk12-h07
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**  
- **V2 (B vs C):**  
  - **B HIGH (B > C):** Increases A by 1, decreases B by 1, decreases D by 1.  
    *Evidence:* Trajectory H07, steps 1 and 5 (before: [7,9,6,6] → after: [8,8,6,5]; before: [7,9,6,5] → after: [8,8,6,4]).  

- **V1 (A vs B):**  
  - **EQUAL (A = B):** Decreases A by 1, others unchanged.  
    *Evidence:* Trajectory H07, step 2 (before: [8,8,6,5] → after: [7,8,6,5]).  

- **V3 (C vs D):**  
  - **C HIGH (C > D):** Increases B by 1, decreases C by 1, others unchanged.  
    *Evidence:* Trajectory H07, steps 3 and 6 (before: [7,8,6,5] → after: [7,9,5,5]; before: [8,8,6,4] → after: [8,9,5,4]).  
  - **EQUAL (C = D):** Increases C by 1, others unchanged.  
    *Evidence:* Trajectory H07, step 4 (before: [7,9,5,5] → after: [7,9,6,5]).  

**Unresolved Cases:**  
- **V2 when B is LOW (B < C):** No evidence in this trajectory.  
- **V1 when A is HIGH or LOW:** Not observed here.  
- **V3 when C is LOW (C < D):** Not tested in this case.  

**Application:**  
Use the observed rules for the specific comparison cases encountered. For untested scenarios (e.g., V2 with B < C), assume alternative changes are possible unless ruled out by further evidence.
