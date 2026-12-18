---
name: state-prediction-tk04-h12
description: |
  Skill: Valve Delta Rules for [V1, V3] Based on Trajectory H12
---

### Skill: Valve Delta Rules for [V1, V3] Based on Trajectory H12

**Supported Rules**  
- **V1**  
  - **EQUAL (A == B):** Δ = [-1, 0, +1, 0]  
    *Example:* Initial [7,7,10,10] → [6,7,11,10] (A↓1, C↑1).  
  - **LOW (A < B):** Δ = [0, +1, 0, 0]  
    *Example:* [6,7,11,10] → [6,8,11,10] (B↑1).  
  - **HIGH (A > B):** Δ = [0, -1, 0, 0] *(untested)*  

- **V3**  
  - **HIGH (C > D):** Δ = [0, 0, 0, +1]  
    *Example:* [6,7,11,10] → [6,7,11,11] (D↑1).  
  - **EQUAL (C == D):** Δ = [0, 0, 0, +1]  
    *Example:* [6,7,11,11] → [6,7,11,12] (D↑1).  
  - **LOW (C < D):** Δ = [0, 0, 0, -1] *(untested)*  

**Unresolved Cases**  
- **V1 HIGH (A > B):** No data to confirm delta.  
- **V3 LOW (C < D):** No data to confirm delta.  

**Notes**  
- V2 rules are not established in this trajectory.  
- All deltas apply to all four tanks simultaneously.  
- Failed episode (reward=0) does not invalidate individual step deltas.  

**Applicability**  
Use these rules for V1 and V3 in future tasks. Avoid applying to V2 or untested cases.
