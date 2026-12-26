---
name: state-prediction-tk01-h03
description: |
  Skill: Valve Action Rules from Trajectory H03
---

### Skill: Valve Action Rules from Trajectory H03

**Supported Rules:**  
1. **V2 (B-C) EQUAL** → `[0, 0, +1, 0]`  
   - Observed in step 1: B=6, C=6 → C increases by 1.  
2. **V3 (C-D) HIGH** → `[+1, 0, +1, 0]`  
   - Observed in steps 2 and 5: C > D → A and C increase by 1.  
3. **V1 (A-B) EQUAL** → `[0, +1, 0, 0]`  
   - Observed in step 3: A=6, B=6 → B increases by 1.  
4. **V2 (B-C) LOW** → `[0, -1, +1, -1]`  
   - Observed in step 4: B=7 < C=8 → B decreases, C increases, D decreases.  
5. **V1 (A-B) HIGH** → `[+1, 0, +1, 0]`  
   - Observed in step 6: A=7 > B=6 → A and C increase by 1.  

**Unresolved Cases:**  
- **V1 (A-B) LOW**, **V2 (B-C) HIGH**, and **V3 (C-D) EQUAL/LOW** are untested in this trajectory. No evidence rules them out.  

**Applicability:**  
- Rules apply only when the specified valve is opened and the comparison matches the observed case. Other scenarios remain uncertain.  

**Evidence:**  
- Trajectory H03 confirms the listed rules but does not validate or invalidate other cases.
