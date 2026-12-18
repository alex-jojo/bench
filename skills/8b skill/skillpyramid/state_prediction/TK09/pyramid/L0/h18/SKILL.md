---
name: state-prediction-tk09-h18
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules**  
- **V1 (A-B):**  
  - **LOW (A < B):** Δ = [0, -1, -1, 0]  
    *Example:* Trajectory H18, step 1: A=7, B=9 → A remains 7, B drops to 8, C drops to 9, D unchanged.  
- **V2 (B-C):**  
  - **LOW (B < C):** Δ = [0, 0, 0, +1]  
    *Example:* Trajectory H18, steps 2–5: B=8, C=9 → D increases by 1 each time.  
- **V3 (C-D):**  
  - **HIGH (C > D):** Δ = [0, 0, +1, 0]  
    *Example:* Trajectory H18, step 6: C=9, D=6 → C increases to 10, D unchanged.  

**Unresolved Cases**  
- **V1:** No data for HIGH (A > B) or EQUAL (A = B).  
- **V2:** No data for HIGH (B > C) or EQUAL (B = C).  
- **V3:** No data for EQUAL (C = D) or LOW (C < D).  

**Observations**  
- The delta vectors apply to all four tanks simultaneously, even if the valve only connects two tanks.  
- The reward of 0 in trajectory H18 indicates the goal [7,7,8,6] was not achieved, but this does not affect the inferred rules.  

**Note:** These rules are derived from the observed cases in trajectory H18. Other scenarios remain untested and could have different deltas.
