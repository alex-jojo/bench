---
name: state-prediction-q06-h02
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Supported Rules:**  
- **K2 (B) - BOTH_RIGHT**: When both blue cards are in positions 4–6, pressing K2 moves the leftmost of the two to the left half (positions 1–3), leaving the other in the right half.  
  - *Evidence*: Trajectory H02, step 3: B cards at positions 5 and 6 → B5 moves to position 2 (left half), B73 remains at position 5 (right half).  

- **K3 (R) - BOTH_RIGHT**: When both red cards are in positions 4–6, pressing K3 swaps them between left and right halves.  
  - *Evidence*: Trajectory H02, step 7: R cards at positions 4 and 5 → R21 moves to position 3 (left half), R37 moves to position 6 (right half).  

**Unresolved Cases:**  
- **K1 (G)** and **K2 (B)** behavior for *SPLIT* and *BOTH_LEFT* cases remains untested in this trajectory.  
- **K2 (B)** behavior for *BOTH_RIGHT* with different initial positions (e.g., positions 5 and 6 vs. 4 and 6) is not fully validated.  

**Applicability:**  
- The supported rules apply to the observed cases in H02. Other scenarios (e.g., K1 on split cards, K2 on split cards) require further testing.  

**Note:** A single example does not confirm universal rules. For instance, K2’s *BOTH_RIGHT* action may depend on the specific positions of the cards within the right half.
