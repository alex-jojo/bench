---
name: state-prediction-q01-h06
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
1. **K1 (Red):**
   - **SPLIT** (one red card in each half): Move the rightmost red card to the front of the entire queue.  
     *Example:* Trajectory H06, Step 2: Red cards at positions 1 (R13) and 6 (R96) → R96 moved to position 1.
   - **BOTH_LEFT** (both red cards in positions 1–3): Swap the two red cards.  
     *Example:* Trajectory H06, Step 3: Red cards at positions 1 (R96) and 2 (R13) → swapped to positions 1 (R13) and 2 (R96).

2. **K2 (Blue):**
   - **SPLIT** (one blue card in each half): Swap the two blue cards.  
     *Example:* Trajectory H06, Step 1: Blue cards at positions 2 (B1) and 4 (B40) → swapped to positions 2 (B40) and 4 (B1).

**Unresolved Case:**
- **K3 (Green):**  
  In Trajectory H06, Step 4, the SPLIT branch (green cards at positions 3 (G34) and 5 (G89)) resulted in G89 moving to position 4 and G34 to position 6. This could imply a rule to move the rightmost green card to the front of the second half and the other to the end, but this is not confirmed by other steps and requires further testing.

**Observations:**
- The trajectory confirms the rules for K1 and K2 under their respective branches.  
- K3's SPLIT behavior is untested in other contexts and may involve a move action not fully captured by the given step.  

**Action Applicability:**
- Use the above rules for K1 and K2.  
- For K3, if SPLIT is encountered, attempt the observed movement (move rightmost green to front of second half and the other to the end), but note it is unverified.  

**Trajectory Evidence:**
- Trajectory H06 confirms K1 (SPLIT → move rightmost to front, BOTH_LEFT → swap) and K2 (SPLIT → swap).  
- K3's SPLIT rule is untested but inferred from H06's final step.
