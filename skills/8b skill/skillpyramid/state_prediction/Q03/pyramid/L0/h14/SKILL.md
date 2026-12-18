---
name: state-prediction-q03-h14
description: |
  Skill: Rearrangement Rules for Keys Based on Color Positions
---

### Skill: Rearrangement Rules for Keys Based on Color Positions

**Supported Rules:**

1. **Key K2 (Color R):**  
   - **BOTH_RIGHT** (both R cards in positions 4–6):  
     Swaps the two R cards with the cards in positions 2 and 6.  
     *Example:* In trajectory H14, pressing K2 when R cards were at positions 4 and 5 swapped B35 (position 2) and G49 (position 6), leaving R cards unchanged in positions 4 and 5.  

2. **Key K1 (Color G):**  
   - **BOTH_LEFT** (both G cards in positions 1–3):  
     Shifts the two G cards to the right by one position.  
     *Example:* In trajectory H14, pressing K1 when G cards were at positions 1 and 2 moved them to positions 2 and 3.  

3. **Key K3 (Color B):**  
   - **BOTH_RIGHT** (both B cards in positions 4–6):  
     Moves the left B card to position 2, leaving the right B card in place.  
     *Example:* In trajectory H14, pressing K3 when B cards were at positions 4 and 6 moved B33 (position 4) to position 2.  
   - **SPLIT** (one B card in each half):  
     Moves the left B card to position 1, leaving the right B card in place.  
     *Example:* In trajectory H14, pressing K3 when B cards were at positions 2 and 6 moved B33 (position 2) to position 1.  

**Unresolved Cases:**  
- **K2 (R) in SPLIT**: No examples provided to determine the rule.  
- **K3 (B) in BOTH_LEFT**: No examples provided to determine the rule.  

**Evidence from Trajectory H14:**  
- The terminal reward of 1 confirms the goal state was achieved within the budget.  
- All steps show consistent application of the above rules, with no contradictions.  

**Note:** These rules are derived from observed transitions and apply to the specific instance. Alternative explanations may exist for unresolved cases.
