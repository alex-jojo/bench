---
name: state-prediction-q11-h05
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**
- **K1 (R):**
  - **BOTH_RIGHT**: `[1,5,3,4,2,6]`  
    *Observed in H05 step 1: Swaps R12 (pos4) and R69 (pos5) to positions 4 and 2, respectively.*
  - **BOTH_LEFT**: *Unresolved*  
    *H05 step 7: Pressing K1 with both R cards in positions 1-3 left the queue unchanged. No further evidence confirms this as a general rule.*

- **K2 (G):**
  - **SPLIT**: `[1,2,3,6,5,4]`  
    *Observed in H05 step 2: Swaps G71 (pos5) and R12 (pos4) to positions 5 and 6.*
  - **BOTH_LEFT**: `[6,1,2,3,4,5]`  
    *Observed in H05 step 5: Moves G71 (pos1) to position 2 and G38 (pos2) to position 1, while shifting other cards right.*

- **K3 (B):**
  - **SPLIT**: `[1,3,4,5,6,2]`  
    *Observed in H05 step 3: Moves B61 (pos4) to position 3 and G38 (pos3) to position 2.*
  - **BOTH_LEFT**: `[4,2,3,1,5,6]`  
    *Observed in H05 step 4: Moves B68 (pos1) to position 4 and B61 (pos3) to position 3.*
  - **BOTH_RIGHT**: `[1,2,3,5,6,4]`  
    *Observed in H05 step 6: Swaps B61 (pos4) and B68 (pos5) to positions 6 and 4, respectively.*

**Unresolved Case:**  
K1/BOTH_LEFT remains untested beyond H05 step 7, where no change occurred. This could indicate an identity rule, but further evidence is needed to confirm.

**Trajectory Reference:**  
- H05 steps 1–7 confirm rules for K2/SPLIT, K3/SPLIT, K3/BOTH_LEFT, K3/BOTH_RIGHT, and K2/BOTH_LEFT.  
- H05 step 7 provides partial insight into K1/BOTH_LEFT, but the rule remains speculative.
