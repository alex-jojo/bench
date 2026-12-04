---
name: state-prediction-q06-h17
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Supported Rules:**
- **K3 (Red):** When both Red cards are **SPLIT** (one in left half, one in right half), pressing K3 moves the **left Red card to position 3** (middle of left half) and the **right Red card to position 5** (middle of right half). This is confirmed in steps H17.1 and H17.4.
- **K2 (Blue):** 
  - When both Blue cards are in the **RIGHT HALF** (positions 4–6), pressing K2 moves the **rightmost Blue card to position 2** (left half). Observed in H17.5.
  - When Blue cards are **SPLIT** (one in left, one in right), pressing K2 moves both to the **LEFT HALF** by swapping their positions with the adjacent left positions. Observed in H17.6.
- **K1 (Green):** Inconsistent behavior observed. When both Green cards are in the **LEFT HALF**, pressing K1 sometimes swaps the second Green card with the third position (H17.2) and sometimes with the sixth position (H17.3). This suggests either untested variability or a more complex rule requiring additional data to resolve.

**Unresolved Case:**  
The exact rule for **K1 (Green)** when both cards are in the left half remains ambiguous due to conflicting outcomes in H17.2 and H17.3. Further trajectories would be needed to confirm a consistent pattern.  

**Citations:**  
- H17.1: K3 (SPLIT → positions 3 and 5).  
- H17.4: K3 (SPLIT → positions 3 and 5).  
- H17.5: K2 (BOTH_RIGHT → position 2).  
- H17.6: K2 (SPLIT → positions 1 and 3).  
- H17.2/H17.3: K1 (BOTH_LEFT → inconsistent outcomes).
