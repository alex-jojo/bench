---
name: state-prediction-q03-h10
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Observed Rules:**  
- **K1 (G):** When green cards are **split** (one in positions 1–3, one in 4–6), swap the **left green card** (position 1) with **position 3**.  
  - *Evidence:* Step 2 of H10 (initial state: G55 in 1, G47 in 4 → swapped to G55 in 3, G47 in 4).  

- **K2 (R):** When red cards are **split** (one in positions 1–3, one in 4–6), swap the **left red card** (position 1 or 2) with **position 3**.  
  - *Evidence:* Step 3 of H10 (R13 in 1, R14 in 5 → swapped to R13 in 2, G55 in 1); Step 4 of H10 (R13 in 2, R14 in 5 → swapped to R13 in 3, B59 in 2).  

- **K3 (B):** When both blue cards are in the **right half** (positions 4–6), swap the **first blue card** (position 4) with **position 2**.  
  - *Evidence:* Step 1 of H10 (B59 in 4, B64 in 6 → swapped to B59 in 2, G47 in 4).  

**Unresolved Cases:**  
- K1 behavior when green cards are **both left** or **both right**.  
- K2 behavior when red cards are **both left** or **both right**.  
- K3 behavior when blue cards are **split** or **both left**.  

**Applicability:**  
These rules apply to the observed scenarios in H10. Other cases remain untested and may have different effects.  

**Terminal Outcome:**  
The trajectory did not reach the goal (reward 0), but the steps align with the derived rules. Further testing is needed to confirm generalization.
