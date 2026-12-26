---
name: state-prediction-q03-h11
description: |
  Skill: Position-Specific Swaps Based on Color Distribution
---

### Skill: Position-Specific Swaps Based on Color Distribution

**Rules:**  
- **K1 (G):** When the two G cards are in a **split** configuration (one in positions 1-3, one in 4-6), swap the **first and third** positions.  
- **K3 (B):** When the two B cards are in **both right** (positions 4-6), swap the **second and fourth** positions.  
- **K2 (R):** When the two R cards are in **both left** (positions 1-3), swap the **first and third** positions.  

**Applicability:**  
These rules apply when the color's cards are in the specified configuration. For example, pressing **K1** in a split case (as in the first step) swaps positions 1 and 3, which aligns with the observed transformation. Similarly, **K3** in both right (step 2) swaps positions 2 and 4, and **K2** in both left (step 4) swaps positions 1 and 3.  

**Unresolved Cases:**  
- **Split cases for other keys (e.g., K2 or K3):** The trajectory does not provide evidence for how these keys behave when their color cards are split.  
- **Both left/right for K3 or K2:** The rules for K3 in both left or split cases, and K2 in both right or split cases, remain untested.  

**Evidence:**  
- Trajectory **H11** confirms that these rules enable reaching the goal within the budget.  
- Steps 1, 2, and 3 directly support the rules for K1, K3, and K2.  

**Caveats:**  
- These rules are provisional and apply only to the observed configurations in this instance.  
- Other configurations (e.g., split for K2 or both left for K3) require further testing.  

This skill allows efficient rearrangement of the queue by leveraging color distribution patterns, as demonstrated in the trajectory.
