---
name: state-prediction-tk06-h18
description: |
  Skill: Valve Action Effects from Observed Trajectory H18
---

### Skill: Valve Action Effects from Observed Trajectory H18

**Observed Rules:**
1. **V2 (B-C comparison):**  
   - **HIGH (B > C):** Increases C by 1, decreases D by 1.  
     *Evidence:* Steps 2, 5, 6 (e.g., [5,9,2,5] → [5,9,3,4] when B=9 > C=2).  

2. **V3 (C-D comparison):**  
   - **LOW (C < D):** Increases B by 1, decreases D by 1.  
     *Evidence:* Steps 1, 3 (e.g., [5,8,2,6] → [5,9,2,5] when C=2 < D=6).  

3. **V1 (A-B comparison):**  
   - **LOW (A < B):** Decreases A by 1.  
     *Evidence:* Step 4 ([5,10,3,3] → [4,10,3,3] when A=5 < B=10).  

**Unresolved Cases:**  
- Effects of **V1** when A = B or A > B.  
- Effects of **V2** when B = C or B < C.  
- Effects of **V3** when C = D or C > D.  

**Notes:**  
- Observed changes do not directly align with the connected tanks of the valve (e.g., V3 affects B and D despite controlling C-D).  
- Trajectory H18 confirms these rules but does not test alternative scenarios.  

**Applicability:**  
Use these rules for actions matching the observed comparison states. Avoid assumptions about untested cases.
