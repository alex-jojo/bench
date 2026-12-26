---
name: state-prediction-q03-h12
description: |
  Skill: Key Press Rearrangement Rules
---

### Skill: Key Press Rearrangement Rules

**Supported Rules:**
1. **Same Half (BOTH_LEFT or BOTH_RIGHT):**  
   - Pressing a key swaps the two cards of its color if they are in the same half (positions 1–3 or 4–6).  
   - Example: Pressing **K2 (R)** when both R cards are in positions 3 and 6 (split) does not apply this rule. However, when both R cards are in the same half (e.g., positions 1 and 2), swapping occurs.  

2. **Split (One in Each Half):**  
   - Pressing a key moves the **left card** of its color to the **front** of the queue, while the **right card** remains in its original position.  
   - Example: Pressing **K2 (R)** when R cards are in positions 3 (left half) and 6 (right half) moves the left R (position 3) to position 1, leaving the right R (position 6) unchanged.  
   - Example: Pressing **K1 (G)** when G cards are in positions 3 (left half) and 4 (right half) moves the left G (position 3) to position 1, leaving the right G (position 4) unchanged.  

**Applicability:**  
- These rules apply to the recorded trajectory (H12) and are consistent with observed steps.  
- **K3 (B)** in step 2 (split: positions 4 and 5) does not follow the expected behavior (e.g., swapping or moving left card to front), indicating unresolved cases.  

**Unresolved Cases:**  
- **K3 (B)** in step 2: The B cards were in positions 4 and 5 (right half), but pressing K3 did not swap them or move one to the front. This suggests alternative rules for **BOTH_RIGHT** or **split** scenarios for B, which are not yet established.  

**Caveats:**  
- The skill is provisional and based on the observed trajectory. Other scenarios (e.g., different splits or same-half arrangements) may require additional rules.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but individual steps (e.g., K1 in step 3) correctly applied the split rule.  

**Trajectory Reference:**  
- **H12** demonstrates the split rule for K1 and K2 but highlights inconsistencies for K3.
