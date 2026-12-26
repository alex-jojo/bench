---
name: state-prediction-q05-h03
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Observed Rules:**

1. **K1 (B inspection):**  
   - *When the two B cards are in SPLIT positions (one in positions 1-3, one in 4-6), pressing K1 causes a left rotation of the entire queue.*  
   - **Evidence:**  
     - Trajectory H03: Steps 2, 3, and 4 show that pressing K1 when B cards are split results in a left rotation (e.g., `[R88, G88, B32, R52, G93, B36]` → `[G88, B32, R52, G93, B36, R88]`).  
     - Consistent across multiple steps in the same trajectory.

2. **K2 (R inspection):**  
   - *When the two R cards are in SPLIT positions, pressing K2 swaps the two G cards (positions 2 and 5 in the initial state).*  
   - **Evidence:**  
     - Trajectory H03: Step 1 shows pressing K2 with R cards split (positions 1 and 4) swaps G93 (position 2) and G88 (position 5).

**Unresolved Cases:**

- **K3 (G inspection):** No observations in this trajectory. The effect of pressing K3 in any state remains untested.  
- **Other states for K1/K2:** Rules for K1/K2 when B/R cards are in `BOTH_LEFT` or `BOTH_RIGHT` positions are not observed here.  

**Applicability:**  
- Use the above rules for K1 and K2 when their respective inspected colors are in SPLIT positions.  
- Avoid assuming these rules apply to other states (e.g., `BOTH_LEFT` or `BOTH_RIGHT`) or to K3 without further evidence.  

**Citations:**  
- Trajectory H03: Steps 1–4 confirm the observed behavior for K1 (B split → rotation) and K2 (R split → G swap).
