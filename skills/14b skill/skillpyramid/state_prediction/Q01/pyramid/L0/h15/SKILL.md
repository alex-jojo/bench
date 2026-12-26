---
name: state-prediction-q01-h15
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**

- **K1 (Red):**  
  - **BOTH_RIGHT** (both red cards in positions 4–6):  
    *Rotate positions 4–6* (move position 4 → 6, 5 → 4, 6 → 5).  
    *Observed in H15 step 1* (before: R45 at 4, R82 at 6 → after: R82 at 5, R45 at 6).

- **K2 (Blue):**  
  - **BOTH_LEFT** (both blue cards in positions 1–3):  
    *Move the right blue card (position 2) to the end of the queue*.  
    *Observed in H15 step 3* (before: B4 at 1, B58 at 2 → after: B58 at 6).  
  - **SPLIT** (one blue in left, one in right):  
    *Swap the two blue cards*.  
    *Observed in H15 step 4* (before: B4 at 1, B58 at 6 → after: B58 at 1, B4 at 6).

- **K3 (Green):**  
  - **SPLIT** (one green in left, one in right):  
    *Move the right green card to the end of the queue*.  
    *Observed in H15 steps 2 and 5* (e.g., G84 at 4 → 6).

**Unresolved Cases:**  
- K1's behavior for **BOTH_LEFT** or **SPLIT** (no evidence in H15).  
- K2's behavior for **BOTH_RIGHT** (no evidence in H15).  
- K3's behavior for **BOTH_LEFT** or **BOTH_RIGHT** (no evidence in H15).

**Note:** Rules are derived from H15 steps where the key and branch match. Unobserved branches remain untested.
