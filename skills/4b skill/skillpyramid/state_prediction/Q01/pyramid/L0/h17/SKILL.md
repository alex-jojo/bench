---
name: state-prediction-q01-h17
description: |
  **Skill Output:**
---

**Skill Output:**  
The key presses for K1, K2, and K3 rearrange the two cards of their respective colors based on their positions:  
- **K1 (R):** When both R cards are *split* (one in first half, one in second), swap them.  
- **K2 (B):** When both B cards are in the *right half* (positions 4–6), move the first B card to the front and the second to the back. If they are already in front/back, pressing K2 swaps them.  
- **K3 (G):** When both G cards are *split*, swap them.  

**Supported Rules:**  
1. **Split (SPLIT):** Swap the two cards of the inspected color.  
2. **Right Half (BOTH_RIGHT):** Move the first card of the color to the front, the second to the back. If already in front/back, swap them.  

**Unresolved Cases:**  
- The exact rule for K2 when both B cards are in the right half (BOTH_RIGHT) is ambiguous. The action in step 2 (moving B79 to front) and step 3 (swapping B12 and B79) suggests a conditional rule that depends on their positions, which may not align with a single universal rule for "BOTH_RIGHT."  

**Evidence:**  
- Trajectory H17 confirms K1 and K3 swap split cards.  
- K2’s behavior in steps 2 and 3 indicates a mix of moving to front/back and swapping, depending on positions.  

**Untested Possibility:**  
The rule for K2 in BOTH_RIGHT might involve moving the two B cards to the front and back regardless of their initial positions, but this is not confirmed by the trajectory.  

**Resolved Cases:**  
- K1 and K3 consistently swap split cards.  
- K2’s action in step 2 (moving B79 to front) and step 3 (swapping B12 and B79) are consistent with the described rules.
