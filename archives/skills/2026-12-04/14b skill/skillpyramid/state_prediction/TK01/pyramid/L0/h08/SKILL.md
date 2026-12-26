---
name: state-prediction-tk01-h08
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules:**

1. **V2 (B & C):**
   - **EQUAL (B = C):**  
     Increases C by +1.  
     *(Trajectory H08, Step 2: [2,2,2,7] → [2,2,3,7])*
   - **LOW (B < C):**  
     Decreases B by -1, increases C by +1, decreases D by -1.  
     *(Trajectory H08, Steps 3–4: [2,2,2,7] → [2,1,4,6] and [2,1,4,6] → [2,0,5,5])*  

2. **V3 (C & D):**
   - **LOW (C < D):**  
     Decreases A by -1, decreases C by -1, increases D by +1.  
     *(Trajectory H08, Step 1: [3,2,3,6] → [2,2,2,7])*
   - **HIGH (C > D):**  
     Increases A by +1, increases C by +1.  
     *(Trajectory H08, Step 6: [3,0,6,5] → [4,0,7,5])*  

3. **V1 (A & B):**
   - **HIGH (A > B):**  
     Increases A by +1, increases C by +1.  
     *(Trajectory H08, Step 5: [2,0,5,5] → [3,0,6,5])*  

**Unresolved Cases:**  
- V1 behavior for EQUAL (A = B) or LOW (A < B) comparisons.  
- V3 behavior for EQUAL (C = D) comparisons.  
- V2 behavior for HIGH (B > C) comparisons.  

**Applicability:**  
The rules above apply to the observed comparison cases in the trajectory. Other scenarios remain untested and cannot be ruled out.  

**Example Evidence:**  
- *V2 (LOW):* Steps 3–4 of H08 show consistent -1/-1/+1/+0 changes across B, C, D.  
- *V3 (LOW):* Step 1 of H08 shows -1/-1/+1 changes in A, C, D.  
- *V1 (HIGH):* Step 5 of H08 shows +1/+0/+1 changes in A, C.  

**Note:** All changes occur simultaneously, and negative levels are clamped to zero.
