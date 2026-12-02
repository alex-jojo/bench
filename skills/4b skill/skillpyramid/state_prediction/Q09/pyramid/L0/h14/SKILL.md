---
name: state-prediction-q09-h14
description: |
  **Skill Output:**
---

**Skill Output:**  
The key presses for each color (K1: R, K2: B, K3: G) rearrange the two cards of the inspected color by swapping them between the left and right halves of the queue. When the two cards are split (one in each half), the key press moves them to the left and right halves. When both cards are in the same half, the key press swaps them to the opposite half. This pattern consistently moves the cards toward the goal state, as evidenced by the trajectory's successful achievement of the target within the budget.  

**Supported Rules:**  
- **Color Swap Rule:** Pressing a key for a color swaps the two cards of that color between the left and right halves of the queue.  
- **Split Handling:** If the two cards are split (one in each half), the key press keeps them split. If both are in the same half, the key press swaps them to the opposite half.  

**Unresolved Cases:**  
- In step 3 (K2: B), the two B cards (B72 in left, B39 in right) are split, but the key press moves both to the right half. This contradicts the expected split behavior, suggesting an exception or alternative rule. However, the overall trajectory still achieves the goal, so this case may be an edge scenario not fully generalized.  

**Citations:**  
- Trajectory ID: H14, Steps 1–6.  
- Final queue matches the goal state after six key presses, confirming the rule's effectiveness in achieving the target.
