---
name: state-prediction-tk09-h18
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**
1. **V1 (A-B) in LOW (A < B):**  
   - **Change Vector:** `[0, -1, 0, 0]`  
   - **Evidence:** Trajectory **H18**, step 1: `before = [7,9,10,2]` → `after = [7,8,9,2]`.  
   - **Explanation:** When A < B, opening V1 decreases B by 1.

2. **V2 (B-C) in LOW (B < C):**  
   - **Change Vector:** `[0, 0, 0, +1]`  
   - **Evidence:** Trajectory **H18**, steps 2–5: `before = [7,8,9,2]` → `after = [7,8,9,3]` (repeated +1 to D).  
   - **Explanation:** When B < C, opening V2 increases D by 1.

3. **V3 (C-D) in HIGH (C > D):**  
   - **Change Vector:** `[0, 0, +1, 0]`  
   - **Evidence:** Trajectory **H18**, step 6: `before = [7,8,9,6]` → `after = [7,8,10,6]`.  
   - **Explanation:** When C > D, opening V3 increases C by 1.

**Unresolved Cases:**  
- No evidence for **V1** in EQUAL or HIGH cases.  
- No evidence for **V2** in EQUAL or HIGH cases.  
- No evidence for **V3** in EQUAL or LOW cases.  

**Conclusion:**  
These rules are supported by the observed steps in **H18**. Other cases remain untested and require further data to confirm or refute.
