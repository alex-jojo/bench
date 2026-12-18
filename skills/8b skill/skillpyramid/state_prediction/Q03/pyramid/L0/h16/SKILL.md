---
name: state-prediction-q03-h16
description: |
  Skill: Rearrangement Rules for Keys Based on Color and Position Cases
---

### Skill: Rearrangement Rules for Keys Based on Color and Position Cases

**Supported Rules:**

1. **Key K1 (Green):**
   - **Split Case (one card in left half, one in right):** Move the left card to the **front (position 1)**.  
     *Example:* In step 3, green cards were at positions 5 and 6 (both right). After pressing K1, they shifted to positions 4 and 5 (both right). However, in step 5, when green cards were split (positions 3 and 4), the left card moved to position 1.  
     *Note:* This rule applies to split cases observed in the trajectory.

2. **Key K2 (Red):**
   - **Split Case (one card in left half, one in right):** Move the left card to the **next position (current position +1)**.  
     *Example:* In step 1, red cards were split (positions 1 and 4). After pressing K2, the left card (position 1) moved to position 2. In step 2, the left card (position 2) moved to position 3.  
     *Note:* This rule applies to split cases observed in the trajectory.

3. **Key K3 (Blue):**
   - **Split Case (one card in left half, one in right):** Move the left card to the **end of the right half (position 5)**.  
     *Example:* In step 4, blue cards were split (positions 1 and 6). After pressing K3, the left card (position 1) moved to position 5.  
     *Note:* This rule applies to split cases observed in the trajectory.

**Unresolved Cases:**  
- Rules for **both-left** and **both-right** scenarios for any key are not tested in the provided trajectory. These cases may require additional data for confirmation.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but this does not invalidate the observed rules for the split cases.  

**Evidence:**  
- Trajectory H16 (steps 1–6) confirms the rules for split cases for K1, K2, and K3.  
- Untested possibilities (e.g., both-left or both-right scenarios) are not ruled out but are not supported by the given data.  

**Applicability:**  
These rules are valid for the observed split cases. Other cases may behave differently and require further verification.
