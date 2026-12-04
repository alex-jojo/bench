---
name: state-prediction-q05-h09
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Supported Rules:**

1. **K1 (B) - BOTH_RIGHT:**  
   When both blue cards are in positions 4–6 (right half), pressing K1 moves the **leftmost blue card** (position 4) to the front (position 1).  
   - *Observed in trajectory H09, step 2: B26 (position 4) → position 1.*

2. **K1 (B) - SPLIT:**  
   When blue cards are split (one in positions 1–3, one in 4–6), pressing K1 swaps their positions:  
   - The **left blue card** moves to the end (position 6).  
   - The **right blue card** moves to position 5.  
   - *Observed in trajectory H09, step 4: B26 (position 1) → 6; B22 (position 6) → 5.*

3. **K3 (G) - BOTH_RIGHT:**  
   When both green cards are in positions 4–6 (right half), pressing K3 moves the **leftmost green card** (position 4) to the front (position 1).  
   - *Observed in trajectory H09, step 1: G86 (position 4) → position 1.*

**Unresolved Cases:**

- **K2 (R) - SPLIT:**  
  In trajectory H09, step 3, pressing K2 when red cards are split (positions 3 and 4) caused **green cards in positions 2 and 5** to swap. This effect is untested in other scenarios and may not generalize.  
  - *No other transitions in this trajectory or instance provide evidence for K2’s behavior in other cases (e.g., BOTH_LEFT, BOTH_RIGHT).*

**Conclusion:**  
The rules for K1 and K3 are supported by observed transitions. K2’s behavior when red cards are split is observed but untested. Future tasks should verify K2’s effects in other configurations (e.g., BOTH_LEFT or BOTH_RIGHT) to confirm consistency.  

**Trajectory Evidence:**  
- H09: Steps 1–4 (K3, K1, K2, K1) demonstrate the above rules.
