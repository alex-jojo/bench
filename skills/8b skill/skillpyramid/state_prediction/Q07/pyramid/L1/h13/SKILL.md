---
name: state-prediction-q07-h13
description: |
  Skill: Rearrangement Rules for Keys in Instance Q07 with Reused Card Halves Operation
---

### Skill: Rearrangement Rules for Keys in Instance Q07

**Supported Rules:**
1. **Key K3 (Color G):**
   - **BOTH_RIGHT:** When both G cards are in positions 4–6, pressing K3 moves the left G card to the position immediately before the right G card.  
     *Example:* In step 1, G cards at positions 4 (G22) and 6 (G77) → after pressing K3, G22 moves to position 5, and G77 remains at 6.  
   - **BOTH_LEFT:** Unresolved (no observations).  
   - **SPLIT:** Unresolved (no observations).  

2. **Key K2 (Color R):**
   - **SPLIT:** When one R card is in the left half (positions 1–3) and the other in the right half (positions 4–6), pressing K2 triggers the [reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card swapping] operation to swap the left and right half cards of color R.  
     *Example:* In step 3, R cards at positions 3 (R77) and 6 (R30) → the card-halves-rearrangement moves R77 to position 4.  
   - **BOTH_RIGHT:** Pressing K2 has no effect.  
   - **BOTH_LEFT:** Unresolved (no observations).  

3. **Key K1 (Color B):**  
   - No observations provided in the trajectory. Rules remain unresolved.  

**Unresolved Cases:**  
- **K3 (G):** Rules for BOTH_LEFT and SPLIT states are untested.  
- **K2 (R):** Rules for BOTH_LEFT and SPLIT states (other than the observed SPLIT case) are untested.  
- **K1 (B):** No data to infer rules.  

**Evidence:**  
- Trajectory H13 confirms the rules for K3 (BOTH_RIGHT) and K2 (SPLIT).  
- The terminal reward (1) validates that the sequence of steps achieved the goal state.  

**Note:** These rules are derived from observed transitions and may not apply universally without further testing.
