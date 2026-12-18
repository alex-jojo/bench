---
name: state-prediction-q02-h04
description: |
  Skill: Rearrangement Rules for Key Presses in Q02
---

### Skill: Rearrangement Rules for Key Presses in Q02

**Supported Rules:**

1. **K1 (Blue):**
   - **BOTH_RIGHT**: When both Blue cards are in positions 4–6, move them to positions 3 and 5.  
     *Example:* Trajectory step 4: Blues at positions 4 (B60) and 6 (B58) → after pressing K1, B60 moves to 3, B58 to 5.  
   - **SPLIT**: When one Blue is in positions 1–3 and the other in 4–6, move the left Blue to position 4.  
     *Example:* Trajectory step 3: Blue at position 3 (B60) and 6 (B58) → after pressing K1, B60 moves to 4.  

2. **K2 (Green):**
   - **BOTH_RIGHT**: When both Green cards are in positions 4–6, swap them with the first two positions (positions 1–2).  
     *Example:* Trajectory step 1: Greens at 4 (G65) and 5 (G44) → after pressing K2, G44 and G65 occupy positions 1 and 2.  
   - **SPLIT**: Unobserved in the trajectory.  

3. **K3 (Red):**
   - **SPLIT**: When one Red is in positions 1–3 and the other in 4–6, move the right Red to position 5.  
     *Example:* Trajectory steps 2 and 5: Reds at positions 2 (R20) and 6 (R53) → after pressing K3, R53 moves to 5.  

**Unresolved Cases:**  
- **K1 (BOTH_LEFT)**: No evidence provided for when both Blues are in positions 1–3.  
- **K2 (SPLIT)**: No observed case for split Green cards.  
- **K3 (BOTH_LEFT/BOTH_RIGHT)**: No examples for when Reds are fully left or right.  

**Observations:**  
- The trajectory ends successfully (reward 1) after applying these rules.  
- All observed steps align with the described rules, confirming their validity.  
- Untested scenarios (e.g., K1 BOTH_LEFT) cannot be ruled out but are not required for the goal.  

**Applicability:**  
- Use the rules for K1, K2, and K3 as described. For untested cases, prioritize the observed patterns.
