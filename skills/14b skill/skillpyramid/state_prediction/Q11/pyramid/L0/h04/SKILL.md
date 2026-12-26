---
name: state-prediction-q11-h04
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**

1. **K1 (inspects R):**
   - **SPLIT** (one R in positions 1-3, one in 4-6): Moves the R card in the first half to position 1, and the card originally in position 1 to position 2.  
     - *Observed in steps 4 (R at 1 and 4) and 7 (R at 3 and 4).*

2. **K2 (inspects G):**
   - **SPLIT** (G cards at positions 3 and 5): Swaps positions 4 and 6.  
     - *Observed in steps 1 and 3.*
   - **SPLIT** (G cards at positions 1 and 6): No change to the queue.  
     - *Observed in step 6.*

3. **K3 (inspects B):**
   - **BOTH_LEFT** (B cards at positions 1 and 2): Swaps positions 1 and 4.  
     - *Observed in step 2.*
   - **SPLIT** (B cards at positions 3 and 6): Swaps positions 2 and 3, and 5 and 6.  
     - *Observed in step 5.*

**Unresolved Cases:**
- **K2**: Effects for G cards in other SPLIT positions (e.g., 2 and 4, 2 and 5) are untested.
- **K3**: Effects for B cards in other SPLIT configurations (e.g., positions 2 and 5) are untested.
- **K1**: Behavior for R cards in other SPLIT scenarios (e.g., positions 2 and 5) is untested.

**Trajectory Evidence:**  
- **H04** confirms the above rules via transitions between states.  
- Unresolved cases remain speculative due to limited data.  

This skill applies to the instance `Q11` and should guide future actions based on observed patterns.
