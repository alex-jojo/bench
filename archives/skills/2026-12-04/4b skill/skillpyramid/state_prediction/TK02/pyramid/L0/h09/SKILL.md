---
name: state-prediction-tk02-h09
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the provided trajectory, the following rules govern the effect of each valve when opened:

1. **Valve V1 (A and B):**  
   - If **A == B**, add **+1 to A** and **0 to B**.  
   - If **A > B**, subtract **-1 from A** and **0 to B**.  
   - If **A < B**, no change to A or B.  

2. **Valve V2 (B and C):**  
   - If **B < C**, subtract **-1 from B** and **0 to C**.  
   - If **B > C**, add **+1 to B** and **0 to C**.  
   - If **B == C**, no change to B or C.  

3. **Valve V3 (C and D):**  
   - If **C > D**, add **+1 to C** and **0 to D**.  
   - If **C < D**, subtract **-1 from C** and **0 to D**.  
   - If **C == D**, no change to C or D.  

**Applicability:**  
These rules are derived from the trajectory's steps, where each valve's effect is determined by the comparison between its assigned tanks. For example:  
- **V1** in step 1 (A=4, B=4) adds +1 to A.  
- **V3** in step 2 (C=5, D=2) adds +1 to C.  
- **V2** in step 4 (B=4, C=5) subtracts 1 from B.  

**Unresolved Cases:**  
- **Step 6** (V2 opened when B=5, C=6): The rule predicts B should decrease by 1 (from 5 to 4), but the after state shows B=2. This discrepancy suggests an untested possibility (e.g., cumulative changes or additional factors not accounted for in the rules).  
- **Step 7** (V1 opened when A=3, B=6): The rule predicts no change (A < B), but the after state shows A=3 (no change), which aligns with the rule.  

**Conclusion:**  
The rules are supported by most steps but require further validation for edge cases like step 6. The trajectory confirms that valves adjust tanks based on their assigned pair's comparison, with changes applied simultaneously and capped at zero.
