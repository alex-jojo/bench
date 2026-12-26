---
name: state-prediction-tk05-h09
description: |
  Provisional Skill: Valve Action Effects Based on Tank Comparisons
---

```markdown
### Provisional Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H09:**

1. **V1 (A-B):**
   - **A HIGH (A > B):**  
     `A-1, B+1, D+1, C=0`  
     *(Observed in step 3: [9,8,9,10] → [8,9,9,11])*  
   - **A LOW (A < B):**  
     `A-1, C+1, B=0, D=0`  
     *(Observed in steps 4-5: [9,8,9,10] → [7,9,10,11] → [6,9,11,11])*  

2. **V2 (B-C):**
   - **B = C:**  
     `A-1, C+1, D-1, B=0`  
     *(Observed in step 1: [10,8,8,10] → [9,8,9,9])*  
   - **B < C:**  
     `A+1, C+1, B=0, D=0`  
     *(Observed in steps 7-8: [6,9,11,12] → [7,9,12,12] → [8,9,13,12])*  

3. **V3 (C-D):**
   - **C = D:**  
     `D+1, A=0, B=0, C=0`  
     *(Observed in steps 2 and 6: [9,8,9,9] → [9,8,9,10]; [6,9,11,12] → [6,9,11,12])*  

**Unresolved Cases:**  
- **V1 when A = B:** No observed data.  
- **V2 when B > C:** Not tested in this trajectory.  
- **V3 when C > D or C < D:** Not tested here.  

**Applicability:**  
The rules above are derived from the trajectory's successful steps (H09). They align with the observed transitions and the goal state. However, alternative explanations for untested scenarios remain possible.  

**Evidence:**  
- Trajectory H09 confirms the above patterns.  
- No conflicting observations in this data.  
```
