---
name: state-prediction-tk05-h11
description: |
  **Skill Output:**
---

**Skill Output:**  
The observed trajectory establishes the following rules for valve effects based on tank comparisons:  

1. **V1 (A and B):**  
   - When **A > B** (HIGH), **A decreases by 1** and **B increases by 1**.  
   - This is confirmed in Step 4, where A=9, B=7 (HIGH) → A=8, B=8.  

2. **V2 (B and C):**  
   - When **B = C** (EQUAL), **C increases by 1**.  
   - When **B < C** (LOW), **B increases by 2** and **C increases by 1**.  
   - This is confirmed in Step 1 (B=7, C=7 → C=8) and Step 2 (B=7, C=8 → B=9, C=9).  

3. **V3 (C and D):**  
   - When **C < D** (LOW), **no change** to either tank.  
   - This is confirmed in Step 3, where C=9, D=10 (LOW) → no change.  

**Unresolved Cases:**  
- The effect of V2 during **B > C** (HIGH) is not observed in the trajectory. The evidence does not rule out the possibility of a different rule (e.g., C increases by 1 or B decreases by 1).  
- The effect of V3 during **C = D** (EQUAL) is untested and cannot be inferred from the given data.  

**Supported Rules:**  
- V1’s effect is strictly tied to the HIGH comparison (A > B).  
- V2’s effect depends on the comparison type (EQUAL or LOW), with specific changes for each.  
- V3’s effect during LOW (C < D) is zero.  

**Citations:**  
- Step 1 (V2, EQUAL → C+1).  
- Step 2 (V2, LOW → B+2, C+1).  
- Step 3 (V3, LOW → no change).  
- Step 4 (V1, HIGH → A-1, B+1).  

This skill is derived from the observed trajectory and cannot generalize beyond the provided data.
