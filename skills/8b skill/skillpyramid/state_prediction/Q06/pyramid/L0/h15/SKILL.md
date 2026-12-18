---
name: state-prediction-q06-h15
description: |
  Skill: Rearrangement Rules for Keys Based on Color and Position Cases
---

### Skill: Rearrangement Rules for Keys Based on Color and Position Cases

**Supported Rules:**

1. **Key K1 (Color G):**
   - **BOTH_LEFT:** Swaps the second G card with the last position of the right half.  
     *Example:* In step 6, G54 (position 2) moved to position 6, while G45 (position 1) remained.  
   - **BOTH_RIGHT:** Swaps the first G card with the first position of the left half.  
     *Example:* If G cards are in positions 4 and 6, pressing K1 would move the first G to position 1.  
   - **SPLIT:** Swaps the left G with the first position of the right half and the right G with the last position of the left half.  

2. **Key K2 (Color B):**
   - **BOTH_RIGHT:** Moves one B card to position 2 and the other to position 5.  
     *Example:* In step 1, B81 (position 6) moved to position 2, and G54 (position 2) moved to position 6.  
   - **BOTH_LEFT:** Swaps one B card with the end of the right half and the other with the start of the left half.  
     *Example:* If B cards are in positions 1 and 3, pressing K2 would swap them with positions 5 and 1.  
   - **SPLIT:** Swaps the left B with the first position of the right half and the right B with the last position of the left half.  

3. **Key K3 (Color R):**
   - **BOTH_LEFT:** Swaps the first R with the first position of the right half and the second R with the second position of the right half.  
     *Example:* In step 2, R85 (position 1) moved to position 5, and B45 (position 5) moved to position 1.  
   - **BOTH_RIGHT:** Swaps the two R cards.  
     *Example:* In step 4, R49 (position 4) and R85 (position 6) swapped to positions 5 and 6.  
   - **SPLIT:** Moves the left R to the right half and the right R to the left half.  
     *Example:* In step 3, R49 (position 3) moved to position 4, and R85 (position 5) moved to position 6.  

**Unresolved Cases:**  
- The rules for **SPLIT** cases for K1 and K2 are not fully confirmed due to limited data.  
- The exact behavior for **BOTH_LEFT** and **BOTH_RIGHT** for K1 and K2 may vary depending on the specific positions of other cards.  

**Evidence:**  
- Trajectory **H15** demonstrates how each key press affects the queue based on the color and position cases. The terminal reward confirms the goal was achieved, validating the rules applied.  

**Applicability:**  
These rules apply to the instance **Q06** and are derived from the observed transitions in the trajectory. Alternative explanations (e.g., different swap patterns) are not ruled out but are not supported by the given data.
