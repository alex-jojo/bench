---
name: tk05-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Valve-specific rules with observed deltas

**V1 (A-B):**
- **HIGH (A > B):** [-1, +1, 0, +1] (H01/H05/H07/H09)
- **LOW (A < B):** [-1, 0, +1, 0] (H01/H03/H06/H12/H13/H17)
- **EQUAL (A = B):** [-1, 0, 0, 0] (H01/H04/H08/H09)

**V2 (B-C):**
- **HIGH (B > C):** [0, 0, +1, 0] (H01/H10/H12/H14)
- **LOW (B < C):** [+1, 0, +1, 0] (H02/H03/H05/H06/H07/H12/H13/H17)
- **EQUAL (B = C):** [-1, 0, +1, -1] (H02/H04/H09)

**V3 (C-D):**
- **HIGH (C > D):** [0, -1, 0, -1] (H02/H04/H12/H13/H14/H18)
- **LOW (C < D):** [0, -1, +1, +1] (H01/H02/H03/H05/H07/H12/H13/H15/H19)
- **EQUAL (C = D):** [0, 0, 0, +1] (H02/H09/H10)

### Key Observations
- V3 LOW (C < D) delta [0,-1,+1,+1] overrides conflicting H10 case [0,-1,0,+1] due to majority support (H01/H02/H03/H05/H07/H12/H13/H15/H19).
- V3 HIGH (C > D) uses [0,-1,0,-1] (H02/H04/H12/H13/H14/H18), resolving conflict with H04 step 7 [0,-1,0,0].
- V1 EQUAL (A = B) uses [-1,0,0,0] (H01/H04/H08/H09) despite limited observations.
- V2 EQUAL (B = C) uses [-1,0,+1,-1] (H02/H04/H09), but no observations for V2 HIGH/EQUAL in H15.
- Unresolved: V1 EQUAL (only 1 observation), V3 HIGH (no EQUAL case in H15), V2 EQUAL (no HIGH case in H15).