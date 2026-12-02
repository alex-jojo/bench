---
name: state-prediction-tk01-h11
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Supported Rules from Trajectory H11:**

1. **V1 (A-B):**
   - **EQUAL (A = B):** Increases B by 1.  
     *(Observed in step 2: [3,3,2,2] → [3,4,2,3])*  
   - **LOW (A < B):** Decreases A by 1, increases B by 1.  
     *(Observed in step 3: [3,4,2,3] → [2,5,1,3])*  

2. **V2 (B-C):**
   - **HIGH (B > C):** Increases B by 1, leaves C unchanged.  
     *(Observed in steps 4–5: [2,5,1,3] → [2,6,1,4] and [2,6,1,4] → [2,7,1,5])*  

3. **V3 (C-D):**
   - **EQUAL (C = D):** Increases D by 1.  
     *(Observed in step 1: [3,3,2,2] → [3,3,2,3])*  
   - **LOW (C < D):** Decreases C by 1, increases D by 1.  
     *(Observed in step 6: [2,7,1,5] → [1,7,0,6])*  

**Unresolved Cases:**
- **V2 (B-C):** No observations for EQUAL (B = C) or LOW (B < C) comparisons.  
- **V3 (C-D):** No observations for HIGH (C > D) comparisons.  

**Applicability:**  
The rules above apply to the observed comparison states in the trajectory. Unlisted cases (e.g., V2 on EQUAL/LOW, V3 on HIGH) remain untested and may differ.  

**Evidence:**  
- Trajectory H11 confirms the rules for V1 (EQUAL/LOW), V2 (HIGH), and V3 (EQUAL/LOW).  
- No contradictions in the recorded steps.  

**Note:** This skill does not claim exclusivity (e.g., "always" or "never") due to limited data.
