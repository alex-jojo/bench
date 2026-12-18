---
name: state-prediction-tk04-h18
description: |
  Skill: Valve Delta Rules from Observed Trajectory
---

### Skill: Valve Delta Rules from Observed Trajectory

**Supported Rules:**
- **V1 (A & B):**  
  - *HIGH (A > B)*: Δ = [1, 0, -1, 1]  
    (A increases by 1, B unchanged, C decreases by 1, D increases by 1)  
    *Example:* Step 3 (before: [11,7,7,6] → after: [12,7,6,7]).

- **V2 (B & C):**  
  - *EQUAL (B = C)*: Δ = [0, 1, 1, 0]  
    (B and C increase by 1, others unchanged)  
    *Example:* Step 2 (before: [11,6,6,6] → after: [11,7,7,6]).  
  - *HIGH (B > C)*: Δ = [1, -1, 1, 0]  
    (A increases by 1, B decreases by 1, C increases by 1, D unchanged)  
    *Example:* Step 4 (before: [12,7,6,7] → after: [13,6,7,7]).

- **V3 (C & D):**  
  - *LOW (C < D)*: Δ = [1, 0, 1, -1]  
    (A and C increase by 1, D decreases by 1)  
    *Example:* Step 1 (before: [10,6,5,7] → after: [11,6,6,6]).  
  - *EQUAL (C = D)*: Δ = [0, 0, 0, 1]  
    (D increases by 1)  
    *Example:* Step 5 (before: [13,6,7,7] → after: [13,6,7,8]).

**Unresolved Cases:**  
- **V1 (A < B):** No observed data.  
- **V2 (B < C):** No observed data.  
- **V3 (C > D):** No observed data.  

**Observations:**  
- The rules are derived from the trajectory H18, which includes 6 steps.  
- All deltas apply simultaneously to all four tanks, even if the valve only connects two.  
- The reward of 0 indicates the goal was not met, but this does not invalidate the derived rules.  

**Note:** These rules are specific to the observed comparisons in the trajectory. Other cases remain untested and may behave differently.
