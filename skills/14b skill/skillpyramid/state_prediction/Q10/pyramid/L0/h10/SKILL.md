---
name: state-prediction-q10-h10
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Observed Rules:**

- **K1 (G):**  
  - **BOTH_RIGHT** (both G cards in positions 4–6): Swaps the left G in the right half with the right G (e.g., H10 step 1: G61 [4] ↔ G87 [6] → G87 [5], G61 [6]).  
  - *Unresolved:* Behavior for BOTH_LEFT or SPLIT cases not tested.

- **K3 (R):**  
  - **BOTH_LEFT** (both R cards in positions 1–3): Moves the first R to the end and the second R to position 2 (e.g., H10 step 2: R77 [1] → [6], R60 [3] → [2]).  
  - **SPLIT** (one R in left, one in right): Moves the right R to the front and the left R to position 3 (e.g., H10 step 5: R77 [5] → [1], R60 [2] → [3]).  
  - *Unresolved:* Behavior for BOTH_RIGHT not tested.

- **K2 (B):**  
  - **SPLIT** (one B in left, one in right): Moves the right B to position 3 and the left B to the end (e.g., H10 step 4: B64 [4] → [3], B52 [2] → [6]).  
  - *Unresolved:* Behavior for BOTH_LEFT or BOTH_RIGHT not tested.

**Applicability:**  
These rules apply to the observed cases in trajectory H10. Each key’s action depends on the spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of its assigned color’s cards. The same key and case always use the same rearrangement rule.

**Unresolved Cases:**  
- K1’s behavior for BOTH_LEFT or SPLIT.  
- K3’s behavior for BOTH_RIGHT.  
- K2’s behavior for BOTH_LEFT or BOTH_RIGHT.  

**Note:** Single examples do not confirm universal rules. Further testing is needed to validate or refine these observations.
