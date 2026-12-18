---
name: state-prediction-q03-h18
description: |
  Skill: Rearrangement Rules for Keys Based on Trajectory H18
---

### Skill: Rearrangement Rules for Keys Based on Trajectory H18

**Supported Rules:**

1. **Key K1 (Green):**  
   - **Case: BOTH_RIGHT**  
     When both green cards are in positions 4–6 (right half), pressing K1 moves them to **split** positions.  
     - **Rule:** The left green card moves to position 3, and the right green card moves to position 5.  
     - *Example:* Initial positions [4, 6] → After K1: [3, 5].  

2. **Key K2 (Red):**  
   - **Case: SPLIT**  
     When one red card is in the left half (positions 1–3) and the other in the right half (positions 4–6), pressing K2 moves the **left red card to the front** (position 1), leaving the right red card unchanged.  
     - *Example:* Initial positions [3, 5] → After K2: [1, 5].  

3. **Key K3 (Blue):**  
   - **Case: SPLIT**  
     When one blue card is in the left half (positions 1–3) and the other in the right half (positions 4–6), pressing K3 moves the **left blue card to the end** (position 6) and the **right blue card to position 3**.  
     - *Example:* Initial positions [1, 4] → After K3: [6, 3].  
     - *Unresolved Case:* In later steps (e.g., positions [3, 6]), pressing K3 moves both blue cards left by one position ([3, 6] → [2, 5]). This suggests an alternative rule for split cases involving overlapping positions, but further evidence is needed to confirm.  

**Applicability:**  
- The rules for K1 and K2 are consistent with the observed steps.  
- The rule for K3 in the **SPLIT** case is partially supported but may have exceptions.  

**Unresolved Cases:**  
- The behavior of K3 in split scenarios where the left blue card is already in the left half (e.g., positions [3, 6]) requires additional data to generalize.  

**Citation:**  
- Trajectory H18 steps 1–5 provide the basis for these rules. The terminal reward of 0 indicates the goal was not achieved, but the steps confirm the key effects.
