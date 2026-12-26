---
name: state-prediction-q06-h10
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**

- **K1 (G):**  
  - *BOTH_LEFT* (both G cards in positions 1–3): Rearranges queue as `[1, 3, 4, 5, 6, 2]` (observed in **H10** steps 1 and 5).  
  - *Unresolved*: No evidence for SPLIT or BOTH_RIGHT cases.

- **K2 (B):**  
  - *BOTH_RIGHT* (both B cards in positions 4–6): Rearranges queue as `[1, 6, 3, 4, 5, 2]` (observed in **H10** step 2).  
  - *BOTH_LEFT* (both B cards in positions 1–3): Rearranges queue as `[4, 1, 2, 3, 5, 6]` (observed in **H10** step 6).  
  - *Unresolved*: No evidence for SPLIT case.

- **K3 (R):**  
  - *SPLIT* (one R card in positions 1–3, one in 4–6): Rearranges queue as `[6, 1, 2, 3, 4, 5]` (observed in **H10** step 3).  
  - *BOTH_RIGHT* (both R cards in positions 4–6): Rearranges queue as `[1, 2, 3, 5, 6, 4]` (observed in **H10** step 4).  
  - *Unresolved*: No evidence for BOTH_LEFT case.

**Applicability:**  
Use the above rules based on the current positions of the inspected color's pair (BOTH_LEFT, SPLIT, BOTH_RIGHT). Unresolved cases (e.g., K1 with SPLIT, K2 with SPLIT, K3 with BOTH_LEFT) remain untested and should be explored in future attempts.  

**Trajectory Evidence:**  
- **H10** confirms the rules for K1 (BOTH_LEFT), K2 (BOTH_RIGHT and BOTH_LEFT), and K3 (SPLIT and BOTH_RIGHT).  
- Terminal reward = 1, confirming the goal was reached within budget.
