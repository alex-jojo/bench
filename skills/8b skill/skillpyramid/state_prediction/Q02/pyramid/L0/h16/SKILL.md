---
name: state-prediction-q02-h16
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **Key K2 (Green):**  
   - **Case: BOTH_LEFT** (both green cards in positions 1–3)  
     - **Action:** Move the **rightmost green card** to the end of the queue.  
     - **Example:** In trajectory `H16`, pressing K2 on `["B70","G20","G11","R40","R38","B51"]` (green at 2 and 3) moved `G20` (position 2) to the end, resulting in `["B70","G11","R40","R38","B51","G20"]`.

2. **Key K3 (Red):**  
   - **Case: SPLIT** (one red card in 1–3, one in 4–6)  
     - **Action:** Move the **rightmost red card** to the end of the queue.  
     - **Example:** In trajectory `H16`, pressing K3 on `["B70","G11","R40","R38","B51","G20"]` (red at 3 and 4) moved `R38` (position 4) to the end, resulting in `["B70","G11","R40","B51","G20","R38"]`.

3. **Key K1 (Blue):**  
   - **Case: SPLIT** (one blue card in 1–3, one in 4–6)  
     - **Action:** Move the **leftmost blue card** one position to the right.  
     - **Example:** In trajectory `H16`, pressing K1 on `["B70","G11","R40","B51","G20","R38"]` (blue at 1 and 4) moved `B70` (position 1) to position 2, resulting in `["B51","B70","G11","R40","G20","R38"]`.

**Unresolved Cases:**  
- **K3 in SPLIT:** If the rightmost red card is already at the end (e.g., position 6), the rule may require moving the leftmost red card to the front (as seen in step 4 of `H16`). However, this contradicts the general "move rightmost to end" rule, suggesting potential ambiguity.  
- **K1 in SPLIT:** The rule assumes the leftmost blue card is moved right, but further testing is needed to confirm if this applies universally or depends on other factors (e.g., position of other cards).  

**Evidence:**  
- The trajectory `H16` successfully reaches the goal state using these rules, confirming their validity for the observed steps.  
- Untested scenarios (e.g., K3 in SPLIT with right red at end) remain unresolved but are not ruled out by current evidence.  

**Applicability:**  
These rules apply to the given instance and trajectory. Future tasks should validate them against additional examples.
