---
name: state-prediction-q06-h11
description: |
  Skill: Rearrangement Rules for Keys K1, K2, and K3
---

### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Supported Rules:**

1. **K1 (Green):**  
   - **Applicability:** When both green cards are in the left half (BOTH_LEFT).  
   - **Action:** Moves the right green card to the right half.  
   - **Example:** In trajectory H11, initial positions of green cards were [1, 3] (BOTH_LEFT). Pressing K1 moved the right green card (position 3) to position 6 (right half).  

2. **K2 (Blue):**  
   - **Applicability:** When blue cards are split (one in each half).  
   - **Action:** Swaps the two blue cards.  
   - **Example:** In trajectory H11, blue cards were split (positions 1 and 5). Pressing K2 swapped them to positions 3 and 6.  

3. **K3 (Red):**  
   - **Applicability:** When red cards are split (one in each half).  
   - **Action:** Moves the left red card one position to the right and the right red card one position to the right.  
   - **Example:** In trajectory H11, red cards were split (positions 2 and 4). Pressing K3 moved them to positions 3 and 5.  

**Unresolved Cases:**  
- **K1 (Green):** Untested when both green cards are in the right half (BOTH_RIGHT) or when split.  
- **K2 (Blue):** Untested when both blue cards are in the same half (BOTH_LEFT or BOTH_RIGHT).  
- **K3 (Red):** Untested when both red cards are in the same half (BOTH_LEFT or BOTH_RIGHT).  

**Observations:**  
- The terminal reward (0) indicates the goal was not reached within the budget, but individual steps (e.g., K2 swapping blue cards) were correct.  
- The rules are consistent with the observed changes in the trajectory.  

**Note:** This skill applies only to the cases explicitly tested in the provided trajectory. Alternative explanations for untested scenarios remain possible.
