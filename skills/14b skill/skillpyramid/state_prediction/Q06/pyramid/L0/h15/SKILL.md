---
name: state-prediction-q06-h15
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**

- **K2 (inspects B):**
  - **BOTH_LEFT:** When both B cards are in positions 1–3, move them to positions 3 and 4.  
    *(Observed in step 5 of H15: B45/B81 moved from positions 2–3 to 3–4.)*
  - **BOTH_RIGHT:** When both B cards are in positions 4–6, move the rightmost B to position 2 and leave the leftmost B in position 5.  
    *(Observed in step 1 of H15: B81 moved from position 6 to 2, B45 remained at 5.)*
  - **SPLIT:** Unobserved; behavior unknown.

- **K3 (inspects R):**
  - **BOTH_LEFT:** When both R cards are in positions 1–3, move them to positions 3 and 5.  
    *(Observed in step 2 of H15: R85/R49 moved from 1–3 to 3–5.)*
  - **SPLIT:** When one R is in 1–3 and the other in 4–6, move them to positions 4 and 6.  
    *(Observed in step 3 of H15: R49/R85 moved from 3–5 to 4–6.)*
  - **BOTH_RIGHT:** When both R cards are in positions 4–6, move them to positions 5 and 6.  
    *(Observed in step 4 of H15: R49/R85 moved from 4–6 to 5–6.)*

- **K1 (inspects G):**
  - **BOTH_LEFT:** When both G cards are in positions 1–3, move the second G to position 6.  
    *(Observed in step 6 of H15: G54 moved from position 2 to 6.)*
  - **SPLIT/BOTH_RIGHT:** Unobserved; behavior unknown.

**Unresolved Cases:**  
- K2's **SPLIT** branch (one B in 1–3, one in 4–6) and K1's **SPLIT/BOTH_RIGHT** branches are untested in this trajectory.  
- No evidence contradicts the above rules; they are derived from the observed transitions in H15.
