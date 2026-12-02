---
name: state-prediction-tk11-h02
description: |
  **Skill Output:**
---

**Skill Output:**  
The observations establish that valve effects depend on the comparison between the two tanks it controls. For **V3 (C and D)**:  
- **EQUAL** (C = D): C increases by 1, D decreases by 1.  
- **HIGH** (C > D): C decreases by 1, D remains unchanged.  
- **LOW** (C < D): No change.  

For **V2 (B and C)**:  
- **EQUAL** (B = C): B decreases by 1, C remains unchanged.  
- **LOW** (B < C): B decreases by 1, C remains unchanged.  
- **HIGH** (B > C): **Unresolved** (no evidence in trajectory).  

**Unverified Cases:**  
- **V1 (A and B)**: No steps in the trajectory, so its behavior is unknown.  
- **V2 HIGH** (B > C): No observed data to confirm rules.  

**Applicability:**  
The trajectory confirms V3 and V2 effects for EQUAL/LOW comparisons. V1 and V2 HIGH remain untested.  

**Trajectory ID:** H02  
**Supported Rules:** V3 EQUAL, HIGH, LOW; V2 EQUAL, LOW.  
**Unresolved:** V2 HIGH, V1 behavior.
