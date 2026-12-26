---
name: state-prediction-tk09-h14
description: |
  Skill: Valve Action Patterns from Trajectory H14
---

### Skill: Valve Action Patterns from Trajectory H14

**Observed Rules:**
1. **V1 (A-B Valve):**  
   - When **A is LOW** compared to B (A < B), the delta is **[0, -1, -1, 0]** (steps 2, 3, 7).  
     - *Example:* Before [3,8,7,2], after [3,7,6,2].  
     - B decreases by 1, C decreases by 1.  

2. **V2 (B-C Valve):**  
   - When **B is HIGH** compared to C (B > C), the delta is **[0, +1, -1, +1]** (step 4).  
     - *Example:* Before [3,6,5,2], after [3,7,4,3].  
     - B increases by 1, C decreases by 1, D increases by 1.  

3. **V3 (C-D Valve):**  
   - When **C is HIGH** compared to D (C > D), the delta is **[0, 0, +1, 0]** (steps 1, 5, 6).  
     - *Example:* Before [3,8,6,2], after [3,8,7,2].  
     - C increases by 1.  

**Unresolved Cases:**  
- **V1:** No data for A = B or A > B.  
- **V2:** No data for B = C or B < C.  
- **V3:** No data for C = D or C < D.  

**Citations:**  
- Trajectory H14, steps 1–7.  
- All observed rules align with the recorded transitions.  

**Note:** This skill applies only to the observed cases. Further evidence is needed to generalize to other comparison cases.
