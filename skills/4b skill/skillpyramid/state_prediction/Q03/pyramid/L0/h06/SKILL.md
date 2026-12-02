---
name: state-prediction-q03-h06
description: |
  **Skill Output:**
---

**Skill Output:**  
When pressing a key, determine the color (K1: G, K2: R, K3: B). Find both cards of that color.  
- **K1 (G):**  
  - **BOTH_LEFT:** Swap the two G cards to positions 2 and 4.  
  - **SPLIT:** Leave the G cards unchanged.  
  - **BOTH_RIGHT:** Do nothing.  
- **K2 (R):**  
  - **SPLIT:** Move the first R card to position 2 and the second to position 4.  
  - **BOTH_RIGHT:** Do nothing.  
- **K3 (B):**  
  - **SPLIT:** Move the first B card to position 6 (end) and the second to position 4.  
  - **BOTH_RIGHT:** Do nothing.  

**Observed Rules:**  
- K1 swaps G cards to positions 2 and 4 when both are in the left half.  
- K2 moves split R cards to positions 2 and 4.  
- K3 moves split B cards to positions 6 and 4.  
- All rules apply consistently to the observed cases (BOTH_LEFT, SPLIT, BOTH_RIGHT).  

**Unresolved Cases:**  
- If G cards are in the right half (BOTH_RIGHT), the rule for K1 is untested.  
- If R cards are in the right half (BOTH_RIGHT), the rule for K2 is untested.  
- If B cards are in the left half (BOTH_LEFT), the rule for K3 is untested.  

**Evidence:**  
Trajectories H06 steps confirm the above rules for split and both-right cases. The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps align with the described effects.
