---
name: state-prediction-q10-h04
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Supported Rules:**

1. **K1 (G):**  
   - **BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K1 moves the leftmost G (position 5) to the front (position 1).  
     *Evidence: Step 2 (before: G44 at 5, after: G44 at 1).*  
   - **SPLIT**: When G cards are split (one in 1–3, one in 4–6), pressing K1 moves the left G to the front.  
     *Evidence: Step 4 (before: G44 at 2, after: G44 at 1).*

2. **K3 (R):**  
   - **SPLIT**: When R cards are split (one in 1–3, one in 4–6), pressing K3 swaps the two R cards with positions 4 and 5.  
     *Evidence: Step 3 (before: R44 at 3, R89 at 4 → after: R44 at 4, R89 at 5).*

3. **K2 (B):**  
   - **BOTH_LEFT**: When both B cards are in positions 1–3, pressing K2 swaps the rightmost B (position 3) with the card in position 5.  
     *Evidence: Step 1 (B76 at 3 → position 5; G44 at 5 → position 3). Step 5 (B76 at 3 → position 5; R89 at 5 → position 3).*  

**Unresolved Cases:**  
- **K2 (B):** The target of the swap (position 5) is not restricted to a specific color, though the observed effects (G44 and R89) suggest the rule applies universally to position 5. No evidence rules out this behavior.  
- **K3 (R):** Effects for **BOTH_LEFT** or **BOTH_RIGHT** configurations are untested in this trajectory.  

**Applicability:**  
- These rules apply when the inspection color’s cards are in the specified configuration. The same key and configuration consistently use the same rearrangement.  

**Citations:**  
- Trajectory H04: Steps 1–7 (observed transitions for K1, K2, K3).  
- Reward: 0 (budget exhausted without reaching the goal, but intermediate steps validate the rules).
