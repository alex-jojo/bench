---
name: state-prediction-q07-h17
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**

1. **K1 (inspects B):**
   - **BOTH_LEFT**: Move blue cards to positions 2 and 4. The red card at position 1 moves to position 2 (observed in step 5 of H17).
   - **BOTH_RIGHT**: Swap red cards at positions 2 and 4 (observed in step 1 of H17).
   - **SPLIT**: Move blue cards to positions 1 and 3, and swap red cards at positions 4 and 6 (observed in step 4 of H17).

2. **K2 (inspects R):**
   - **BOTH_LEFT**: Move the left red card (position 1) to position 5 (observed in step 3 of H17).
   - **SPLIT**: Move the left red card (position 1) to position 2 (observed in step 6 of H17).

3. **K3 (inspects G):**
   - **BOTH_LEFT**: Move the first green card (position 1) to the end (position 6), and the second green card (position 3) to position 2 (observed in step 2 of H17).

**Applicability:**  
Each rule applies when the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) matches the positions of the inspected color's cards. The rules are derived from the observed transitions in trajectory H17.

**Unresolved Cases:**  
No untested branches for any key in this instance. All branches for K1, K2, and K3 were observed in H17.
