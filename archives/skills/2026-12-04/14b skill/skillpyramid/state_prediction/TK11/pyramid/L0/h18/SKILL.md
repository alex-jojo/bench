---
name: state-prediction-tk11-h18
description: |
  Provisional Skill for Valve Operations
---

### Provisional Skill for Valve Operations

**Observed Rules from Trajectory H18:**
- **V1 (A vs B):** When `A > B` (HIGH), **B increases by 1**.  
  *(Observed in step 6: [8,4,3,0] → [8,5,3,0].)*  
- **V2 (B vs C):** When `B > C` (HIGH), **D decreases by 1** (clamped to 0 if already 0).  
  *(Observed in steps 1, 3: [8,6,5,2] → [8,6,5,1], [8,5,4,1] → [8,5,4,0].)*  
- **V3 (C vs D):** When `C > D` (HIGH), **B and C decrease by 1**.  
  *(Observed in steps 2, 4: [8,6,5,1] → [8,5,4,1], [8,5,4,0] → [8,4,3,0].)*  

**Applicability:**  
These rules apply **only when the comparison between the valve’s assigned tanks is HIGH** (left > right).  

**Unresolved Cases:**  
- **EQUAL or LOW comparisons** for any valve are **untested** in this trajectory.  
- **Interactions** with other valves (e.g., simultaneous changes) are not observed here.  

**Key Constraints:**  
- Changes are applied **simultaneously** to all four tanks.  
- Levels **cannot drop below 0** (e.g., step 5: D = 0 → no further decrease).  

**Evidence:**  
- Trajectory H18 steps 1–6 confirm the above patterns under HIGH conditions.  
- No evidence supports or contradicts rules for EQUAL/LOW comparisons.
