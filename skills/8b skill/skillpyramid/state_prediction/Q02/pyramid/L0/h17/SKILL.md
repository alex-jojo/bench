---
name: state-prediction-q02-h17
description: |
  Skill: Key Press Rearrangement Rules
---

### Skill: Key Press Rearrangement Rules

**Supported Rules:**
- **Both in Same Half (Left/Right):** Pressing a key moves the **left card** of the color to the **front** of the queue, leaving the **right card** in its original position.  
  - *Example:* Pressing **K1** (blue) when both blue cards are in the right half (positions 4–6) moves the left blue card (position 4) to position 1, while the right blue card (position 6) remains.  
  - *Example:* Pressing **K2** (green) when both green cards are in the right half (positions 5–6) moves the left green card (position 5) to position 1, leaving the right green card (position 6) unchanged.  

- **Split (One in Each Half):** Pressing a key moves the **right card** of the color to the **second half**, while the **left card** remains in the first half.  
  - *Example:* Pressing **K1** (blue) when split (positions 2 and 4) moves the right blue card (position 4) to position 3, leaving the left blue card (position 2) in place.  
  - *Example:* Pressing **K3** (red) when split (positions 2 and 6) moves the right red card (position 6) to position 5, while the left red card (position 2) stays.  

**Applicability:**  
- These rules apply to all keys (K1, K2, K3) based on the observed trajectory (H17).  
- The **same key and case** (e.g., K1 with split) consistently use the same rearrangement rule.  

**Unresolved Cases:**  
- **Both in Left Half:** No evidence in the trajectory to confirm the behavior of pressing a key when both cards are in the left half.  
- **Split with Different Key Patterns:** While split cases for K1, K2, and K3 follow the described rules, variations in exact positions (e.g., K1 moves right card to position 3 vs. 5) suggest potential dependencies on context not fully captured.  

**Citations:**  
- Trajectory **H17** demonstrates the rules for both same-half and split scenarios for all three keys.  
- The terminal reward confirms the rules enabled reaching the goal state.  

**Note:** This skill is provisional and assumes the observed patterns generalize to untested cases.
