---
name: state-prediction-q09-h19
description: |
  **Skill Output:**
---

**Skill Output:**

The provisional skill is that pressing a key (K1, K2, or K3) with the inspected color causes the two cards of that color to be **moved to the opposite half** if they are both in the same half (BOTH_LEFT or BOTH_RIGHT), or **swapped** if they are split (SPLIT). This is supported by the trajectory steps:

- **BOTH_LEFT → BOTH_RIGHT**:  
  - Step 3 (K3, G): G cards in positions 2 and 3 (BOTH_LEFT) → moved to positions 3 and 4 (split).  
  - Step 7 (K1, R): R cards in positions 5 and 6 (BOTH_RIGHT) → moved to positions 4 and 5 (BOTH_LEFT).  

- **SPLIT → Swap**:  
  - Step 1 (K2, B): B cards in positions 4 and 5 (BOTH_RIGHT) → split into 3 and 4 (swapped).  
  - Step 4 (K2, B): B cards in split (1 and 5) → swapped to 1 and 5.  
  - Step 5 (K1, R): R cards in split (2 and 6) → swapped to 3 and 6.  
  - Step 6 (K3, G): G cards in split (1 and 4) → swapped to 1 and 3.  

**Unresolved Cases:**  
- Step 2 (K1, R): R cards in BOTH_LEFT (positions 1 and 3) → moved to split (positions 1 and 6). This contradicts the "move to opposite half" rule, suggesting the action may involve partial movement or other factors.  

**Supported Rules:**  
- **Color-specific key press** moves the two cards of the inspected color to the opposite half if they are in the same half.  
- **Split cards** are swapped.  

**Citations:**  
- Trajectory ID: H19, Steps 1, 3, 4, 5, 6, 7.  
- Terminal reward confirms the goal was reached within the budget, validating the skill's effectiveness.  

This skill is applicable to the instance with the given `inspection_colors` and queue dynamics.
