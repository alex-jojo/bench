---
name: state-prediction-q01-h06
description: |
  **Skill:** Pressing a key swaps the two cards of the color assigned to that key.
---

**Skill:** Pressing a key swaps the two cards of the color assigned to that key.  
**Rules:**  
- **K1 (Red):** Swaps the two Red cards in the queue.  
- **K2 (Blue):** Swaps the two Blue cards in the queue.  
- **K3 (Green):** Swaps the two Green cards in the queue.  

**Applicability:**  
- The rule applies regardless of the positions of the two cards (BOTH_LEFT, BOTH_RIGHT, or SPLIT).  
- Each key press swaps the two cards of its assigned color, as evidenced by the trajectory steps.  

**Unresolved Cases:**  
- The problem states that the same key and case (e.g., SPLIT) use the same rule, but this trajectory only includes one instance of each case. Other scenarios (e.g., non-split positions) may yield different outcomes, though the evidence here supports swapping in all cases.  

**Cited Trajectory:**  
- **H06:** Steps 1–4 confirm that pressing K1, K2, and K3 swaps their respective color cards. The final queue matches the goal, validating the rule.  

**Note:** A single example (e.g., this trajectory) does not prove a universal rule, but the consistent effect across all steps supports the skill. Alternative explanations (e.g., moving cards instead of swapping) are ruled out by the observed outcomes.
