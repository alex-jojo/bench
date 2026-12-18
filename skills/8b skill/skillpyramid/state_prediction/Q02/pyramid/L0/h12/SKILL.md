---
name: state-prediction-q02-h12
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**
1. **Key K1 (Blue):**
   - **Split Case:** Moves the left blue card one position to the left.  
     *Example:* When blue cards are in positions 3 and 5 (split), pressing K1 moves the left card (position 3) to position 4.  
     *Example:* When blue cards are in positions 4 and 5 (split), pressing K1 moves the left card (position 4) to position 3.  
   - *Unresolved:* No observed cases for BOTH_LEFT or BOTH_RIGHT for K1.

2. **Key K2 (Green):**
   - **Split Case:** Moves the left green card to position 1, leaving the right green card unchanged.  
     *Example:* When green cards are in positions 4 and 5 (split), pressing K2 moves the left card (position 4) to position 1.  
   - *Unresolved:* No observed cases for BOTH_LEFT or BOTH_RIGHT for K2.

3. **Key K3 (Red):**
   - **Split Case:** Moves the right red card one position to the left.  
     *Example:* When red cards are in positions 3 and 6 (split), pressing K3 moves the right card (position 6) to position 5.  
   - *Unresolved:* No observed cases for BOTH_LEFT or BOTH_RIGHT for K3.

**Observations:**
- The rules apply consistently within the observed split cases.  
- Unresolved cases (BOTH_LEFT or BOTH_RIGHT) for any key are not tested in this trajectory.  
- The terminal reward (reward=1) confirms the goal was achieved via the recorded steps, validating the rules' applicability in the split scenarios.  

**Citations:**  
- Trajectory H12, steps 1–7.  
- Public task context: Inspection colors and card positions.  

**Note:** These rules are derived from the given trajectory and may not generalize to all possible states.
