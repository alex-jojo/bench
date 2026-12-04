---
name: state-prediction-tk11-h09
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules for Valve Changes:**

1. **V3 (C-D Pair):**  
   - **EQUAL (C = D):**  
     - B decreases by 1, C increases by 1, D decreases by 1.  
     *(Example: Step 1 of H09: [4,3,5,5] → [4,2,6,4])*  
   - **HIGH (C > D):**  
     - B decreases by 1, C decreases by 1, D remains unchanged.  
     *(Example: Step 3 of H09: [4,1,6,5] → [4,0,5,5])*  
   - **LOW (C < D):**  
     - B increases by 1, C and D remain unchanged.  
     *(Example: Step 5 of H09: [4,0,5,6] → [4,1,5,6])*  

2. **V2 (B-C Pair):**  
   - **LOW (B < C):**  
     - B decreases by 1.  
     - D increases by 1 **only when D is not already at a level that would exceed the goal** (e.g., Step 2 and Step 8 of H09).  
     *(Inconsistent in Step 4 and Step 6 of H09, where D did not change despite B being LOW.)*  

**Unresolved Cases:**  
- The exact condition under which V2 affects D (e.g., when D is "not at a critical level") remains untested.  
- The trajectory does not confirm whether V2's D+1 is a universal rule or context-dependent.  

**Supported Rules:**  
- V3's changes are fully consistent with all observed steps.  
- V2's B-1 is confirmed in all cases where B < C.  

**Trajectory Evidence:**  
- **H09 Steps 1, 3, 5:** Confirm V3's EQUAL, HIGH, and LOW rules.  
- **H09 Steps 2, 8:** Confirm V2's B-1 and D+1 when B < C.  

**Conclusion:**  
Apply V3's changes based on C-D comparison, and V2's B-1 when B < C. Further testing is needed to clarify V2's effect on D.
