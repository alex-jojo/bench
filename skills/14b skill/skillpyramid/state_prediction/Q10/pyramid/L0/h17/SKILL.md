---
name: state-prediction-q10-h17
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Supported Rules:**

- **K1 (G):**
  - **SPLIT** (G cards in positions 3 and 4): Swaps positions 1 and 3. *(Observed in step 3 of H17)*
  - **BOTH_LEFT** (G cards in positions 1 and 2): Moves position 6 to front, shifting Gs right. *(Observed in step 5 of H17)*
  - **BOTH_RIGHT** (G cards in positions 5 and 6): Moves position 4 to end, shifting Gs left. *(Observed in step 1 of H17)*

- **K2 (B):**
  - **SPLIT** (B cards in positions 2 and 6): Swaps positions 2 and 3. *(Observed in step 2 of H17)*
  - **BOTH_LEFT** (B cards in positions 1 and 2): Swaps position 2 with 6, and moves R cards to positions 3 and 4. *(Observed in step 6 of H17)*
  - **BOTH_RIGHT** (B cards in positions 5 and 6): Swaps positions 1 and 2 with 2 and 3. *(Observed in step 4 of H17)*

- **K3 (R):**
  - **BOTH_RIGHT** (R cards in positions 4 and 5): Swaps positions 2 and 6. *(Observed in step 6 of H17)*

**Applicability:**  
These rules apply to the specific branches (SPLIT, BOTH_LEFT, BOTH_RIGHT) of each key’s inspected color as observed in trajectory H17. The rules are consistent with the transitions in the successful episode.

**Unresolved Cases:**  
- No evidence for K1 when G is in **BOTH_LEFT** (tested in step 5) or **SPLIT** (tested in step 3).  
- No evidence for K3 when R is in **SPLIT** or **BOTH_LEFT**.  
- Rules for K2 when B is in **SPLIT** (tested in step 2) and **BOTH_RIGHT** (tested in step 4) are supported, but **BOTH_LEFT** (tested in step 6) is confirmed.  

**Citations:**  
- Trajectory H17, steps 1–7.  
- Terminal reward confirms the goal was reached using these rules.
