---
name: state-prediction-tk11-h16
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Supported Rules:**  
- **V3 (C-D comparison):** When C is HIGH compared to D, opening V3 decreases B and C by 1, leaving A and D unchanged.  
- **V2 (B-C comparison):** When B is LOW compared to C, opening V2 decreases B by 1 and increases D by 1, leaving A and C unchanged.  

**Applicability:**  
These rules apply to the observed cases in trajectory **H16**, where:  
- V3 was opened with C > D (HIGH), resulting in [0, -1, -1, 0] changes.  
- V2 was opened with B < C (LOW), resulting in [0, -1, 0, +1] changes.  

**Unresolved Cases:**  
- No evidence exists for V3 in EQUAL or LOW (C < D) comparisons, or for V2 in HIGH (B > C) or EQUAL comparisons.  
- Other valves (V1) are not tested in this trajectory.  

**Note:** These rules are specific to the observed conditions and do not generalize beyond the tested scenarios.
