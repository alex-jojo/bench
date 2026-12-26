---
name: state-prediction-q02-h10
description: |
  Skill: Color-Based Rearrangement Rules for Key Presses
---

### Skill: Color-Based Rearrangement Rules for Key Presses

**Supported Rules:**  
- **Both cards in the same half (left or right):** Pressing the key swaps the two cards with the opposite half. Specifically:  
  - If both cards are in the **right half (positions 4–6)**, the **left card** moves to the **first position (1)** of the left half.  
  - If both cards are in the **left half (positions 1–3)**, the **right card** moves to the **last position (6)** of the right half.  
- **Split cards (one in left, one in right):** Pressing the key **swaps the two cards** (e.g., moves the right card to the left half and vice versa).  

**Applicability:**  
These rules apply to the keys **K1 (blue)**, **K2 (green)**, and **K3 (red)** based on the observed trajectory **H10**. For example:  
- Pressing **K1 (blue)** when both cards are in the right half (positions 3 and 4) moved the left card to position 1.  
- Pressing **K1** when split (positions 1 and 4) swapped the cards to positions 1 and 2.  

**Unresolved Cases:**  
- The exact mechanics for **K2 (green)** and **K3 (red)** in other scenarios (e.g., different splits or positions) are not tested in this trajectory.  
- The rule assumes the same rearrangement logic applies universally, but alternative effects (e.g., different swap patterns) remain possible.  

**Evidence:**  
- Trajectory **H10** shows consistent behavior for **K1** under both split and same-half conditions.  
- The terminal reward of **0** indicates the goal was not achieved, but the steps provide clear examples of the key’s effects.  

**Note:** This skill is provisional and applies only to the observed conditions in **H10**. Other scenarios may require additional testing.
