---
name: state-prediction-q04-h05
description: |
  Skill: Rearrangement Rules for Key Presses with Shared Operation
---

### Skill: Rearrangement Rules for Key Presses with Shared Operation

**Rules:**
1. **K1 (Red):**  
   - **Case: BOTH_RIGHT** (both red cards in positions 4–6) → **Swap first and last elements**.  
   - *Example:* Trajectory H05, Step 1: Pressing K1 swaps positions 1 (B14) and 6 (G48).  

2. **K2 (Green):**  
   - **Case: BOTH_LEFT** (both green cards in positions 1–3) → **Swap positions 2 and 4**.  
   - *Example:* Trajectory H05, Step 2: Pressing K2 swaps positions 2 (B12) and 4 (R88).  

3. **K3 (Blue):**  
   - **Case: BOTH_RIGHT** (both blue cards in positions 4–6) → **Move blue cards to positions 3 and 5** (swap with elements at those positions).  
   - *Example:* Trajectory H05, Step 3: Pressing K3 moves B12 (pos 4) to 3 and B14 (pos 6) to 5.  

**Applicability:**  
- These rules are derived from observed transitions in the trajectory.  
- **Unresolved Cases:**  
  - For **K3**, the exact mechanism (e.g., swapping with specific positions or shifting) requires further testing.  
  - **K1** and **K2** rules are consistent with the given steps but may not generalize to all scenarios.  

**Evidence:**  
- Trajectory H05 confirms the rules for K1 (Step 1), K2 (Step 2), and K3 (Step 3).  
- The terminal reward (0) indicates the goal was not reached within the budget, but the rules are validated by intermediate state changes.  

**Note:** Alternative explanations (e.g., different position swaps) are possible but not ruled out by the current data.

[reuse skill: move-right-card-to-left-half-in-split-cases | when: split cases | provides: move right card to left half]
