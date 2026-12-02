---
name: state-prediction-q01-h09
description: |
  **Skill Extracted:**
---

**Skill Extracted:**  
Pressing a key with a color swaps the two cards of that color if they are in the same half (BOTH_LEFT or BOTH_RIGHT). If the cards are split (one in each half), the second card of the color is moved to the end of the queue. This rule applies consistently for all keys (K1, K2, K3) based on the observed steps.  

**Supported Rules:**  
1. **Same Half (BOTH_LEFT/BOTH_RIGHT):** Swap the two cards of the color.  
   - Example: K1 (R) swaps R14 (4) and R38 (6) in step 2.  
   - Example: K2 (B) swaps B22 (2) and B68 (6) in step 4.  

2. **Split (SPLIT):** Move the second card of the color to the end of the queue.  
   - Example: K3 (G) moves G13 (5) to the end in step 1.  
   - Example: K1 (R) moves R14 (6) to the end in step 3.  

**Unresolved Cases:**  
- Step 6 (K3, G): Cards G13 (2) and G14 (6) are split, but the action moves G13 to position 3 instead of the end. This contradicts the "move second card to end" rule.  
- Step 7 (K1, R): Cards R14 (3) and R38 (4) are split, but the action swaps them to positions 1 and 4, not following the "move second to end" rule.  

**Evidence:**  
- Trajectory ID H09, steps 1, 2, 4, 6, 7.  
- Final state matches the goal, confirming the rule applies in some cases but not all.  

**Alternative Explanation:**  
The rule may vary based on the key’s color, but the provided steps do not fully support a consistent pattern. The skill is based on majority evidence, with exceptions noted.
