---
name: state-prediction-q02-h14
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**

- **K1 (inspects B):**
  - **SPLIT** (B cards in positions 3 and 5): Rotate the first four positions **left by one** (positions 1→2→3→4→1).  
    *Evidence*: Trajectory H14, step 2: `[G58, R63, B52, R79, B99, G43]` → `[R79, G58, R63, B52, B99, G43]`.
  - **BOTH_RIGHT** (B cards in positions 4 and 5): Swap positions 3 and 4, and move the card from position 6 to position 5.  
    *Evidence*: Trajectory H14, step 3: `[R79, G58, R63, B52, B99, G43]` → `[R79, G58, B52, B99, G43, R63]`.

- **K2 (inspects G):**
  - **BOTH_RIGHT** (G cards in positions 5 and 6): Move the leftmost G to position 1, shifting the first four cards right.  
    *Evidence*: Trajectory H14, step 1: `[R63, B52, R79, B99, G58, G43]` → `[G58, R63, B52, R79, B99, G43]`.
  - **SPLIT** (G cards in positions 2 and 5): Swap positions 3 and 6.  
    *Evidence*: Trajectory H14, step 4: `[R79, G58, B52, B99, G43, R63]` → `[R79, G58, R63, B99, G43, B52]`.

- **K3 (inspects R):**
  - **BOTH_LEFT** (R cards in positions 1 and 3): Swap positions 1 and 2.  
    *Evidence*: Trajectory H14, step 5: `[R79, G58, R63, B99, G43, B52]` → `[R63, R79, G58, B99, G43, B52]`.

**Unresolved Cases:**  
- No evidence for K1 on BOTH_LEFT or K2 on BOTH_LEFT.  
- K1's rule for BOTH_RIGHT may involve more than just swapping positions 3 and 4 (e.g., position 6 movement).  
- K2's SPLIT rule (swap 3 and 6) assumes the G cards are in positions 2 and 5; untested for other SPLIT configurations.  

**Action Plan:**  
Apply the above rules for the inspected color and branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the current queue. Unresolved cases should be treated as unknown and may require further testing.
