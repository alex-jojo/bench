---
name: state-prediction-q12-h07
description: |
  Skill: Color-Specific Rearrangement Rules for Card Positions
---

### Skill: Color-Specific Rearrangement Rules for Card Positions

**Supported Rules:**  
1. **K1 (Blue):** When both Blue cards are in the left half (positions 1–3), pressing K1 moves one Blue card to the right half (positions 4–6) and swaps it with a card in the left half.  
   - *Example:* In step 1, Blue cards were in positions 1 and 2 (left half). After pressing K1, one Blue card (B1) moved to position 4 (right half), and a Green card (G34) moved to position 2.  
   - *Applicability:* Only when both Blue cards are in the left half.  

2. **K2 (Green):** When both Green cards are in the right half (positions 4–6), pressing K2 moves one Green card to the left half (positions 1–3) and swaps it with a card in the right half.  
   - *Example:* In step 2, Green cards were in positions 4 and 6 (right half). After pressing K2, one Green card (G32) moved to position 3 (left half), and a Red card (R97) moved to position 6.  
   - *Applicability:* Only when both Green cards are in the right half.  

3. **K3 (Red):** When Red cards are split (one in left, one in right), pressing K3 swaps their positions.  
   - *Example:* In step 4, Red cards were in positions 4 and 5 (split). After pressing K3, the Red cards remained in positions 4 and 5, but other cards (e.g., B69 and G34) were swapped between positions 1 and 6.  
   - *Applicability:* Only when Red cards are split.  

**Unresolved Cases:**  
- **K1 (Blue) when split:** If Blue cards are split (one in left, one in right), the effect is unclear (no observed examples in the trajectory).  
- **K2 (Green) when split:** If Green cards are split, the effect is unclear (no observed examples in the trajectory).  
- **K3 (Red) when both in left/right:** If both Red cards are in the same half, the effect is unclear (no observed examples in the trajectory).  

**Evidence:**  
- The terminal reward (1) confirms the goal was achieved within the budget, validating the observed rules.  
- Transitions in failed episodes (e.g., steps with unchanged queues) suggest that some key presses may have no effect in certain configurations, but this is not tested here.  

**Caveats:**  
- These rules are provisional and derived from this single trajectory. Other configurations may behave differently.  
- The observed rules do not cover all possible cases (e.g., split colors for K1/K2 or both in same half for K3).  

**Trajectory Reference:** H07 (instance Q12).
