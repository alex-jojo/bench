---
name: state-prediction-tk06-h19
description: |
  Skill: Valve Action Rules from Trajectory H19
---

### Skill: Valve Action Rules from Trajectory H19

**Supported Rules:**
1. **V1 (A-B):** When A is **LOW** compared to B (A < B), opening V1 decreases A by 1 and leaves B unchanged.  
   - *Evidence:* Steps 2, 5, 6 (A:6→5, 5→4, 4→3; B:8→9, 10→10, 10→10).  

2. **V3 (C-D):**  
   - If C is **HIGH** compared to D (C > D), opening V3 decreases C by 1 and increases D by 1.  
     - *Evidence:* Step 1 (C:8→7, D:6→7).  
   - If C and D are **EQUAL**, opening V3 leaves all tanks unchanged.  
     - *Evidence:* Step 4 (C:7→7, D:7→7).  

**Unresolved Cases:**  
- **V2 (B-C):** Only one observed case (Step 3): B=9 (HIGH) vs. C=7. The after-state shows C increases by 1 (C:7→8) and **D decreases by 1** (D:7→6), which contradicts V2’s assignment to B and C (D is unassigned). This suggests either:  
  - A **data inconsistency** (D should not change), or  
  - A **tentative rule** for V2 (HIGH: C+1, D-1), though this is untested and conflicts with valve assignments.  

**Limitations:**  
- No evidence for V1 in HIGH/EQUAL cases or V2 in other comparison states.  
- Step 7’s after-state (A:3→4) during V3 (C-D EQUAL) violates valve assignments, likely a data error.  

**Conclusion:**  
Apply V1’s LOW rule and V3’s HIGH/EQUAL rules strictly. Treat V2’s observed behavior with caution due to inconsistencies.
