---
name: state-prediction-tk05-h18
description: |
  The skill is derived from trajectory H18, where valve effects are determined by the comparison between connected tanks:
---

The skill is derived from trajectory H18, where valve effects are determined by the comparison between connected tanks:  
- **V1 (A-B)**: When **A > B (HIGH)**, **A decreases by 1** and **B increases by 1** (observed in steps 5 and 6).  
- **V2 (B-C)**: When **B > C (HIGH)**, **C increases by 1** (observed in steps 1 and 2).  
- **V3 (C-D)**: When **C > D (HIGH)**, **D decreases by 1** (observed in steps 3 and 4).  

**Unresolved cases**:  
- **EQUAL** or **LOW** comparisons for all valves are not observed in the trajectory, so their effects cannot be inferred.  
- The goal [5,7,5,2] was not reached (final state [6,7,5,2]), likely due to budget exhaustion (6 steps).  

**Rules supported**:  
- Valve effects are strictly tied to the comparison between its connected tanks, with changes applied simultaneously.  
- No other cases (EQUAL/LOW) are validated in this instance.
