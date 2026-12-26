---
name: state-prediction-tk06-h16
description: |
  Skill: Valve Action Rules from Trajectory H16
---

### Skill: Valve Action Rules from Trajectory H16

**Observed Rules:**
1. **V1 (A-B valve)**:
   - **Comparison Case: LOW (A < B)** → Delta: `[-1, 0, 0, 0]`  
     *Applies when A < B: Decreases A by 1, leaves others unchanged.*  
     *Evidence: Step 1 of H16 ([3,5,8,8] → [2,5,8,8]).*

2. **V3 (C-D valve)**:
   - **Comparison Case: EQUAL (C = D)** → Delta: `[1, 0, 0, 0]`  
     *Applies when C = D: Increases A by 1, leaves others unchanged.*  
     *Evidence: Steps 2–4 of H16 (three applications of V3 on [2,5,8,8] → [5,5,8,8]).*

**Unresolved Cases:**
- **V1** in HIGH (A > B) or EQUAL (A = B) cases: Not tested in H16.
- **V3** in HIGH (C > D) or LOW (C < D) cases: Not tested in H16.

**Applicability:**
- Rules are specific to the observed comparison cases and valves in H16. Other scenarios (e.g., V1 in HIGH, V3 in HIGH/LOW) remain untested and require further data.  
- The trajectory’s goal ([5,5,7,7]) was not reached due to unresolved C/D adjustments (stuck at 8,8), suggesting additional rules or actions may be needed for those tanks.
