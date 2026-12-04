---
name: state-prediction-q12-h10
description: |
  Skill for Instance Q12
---

### Skill for Instance Q12

**Key Rules Observed:**

- **K1 (B - Blue):**
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, the second blue card (position 2) moves to position 4.  
    *(Observed in step 2: B33 moved from position 2 → 4.)*
  - **SPLIT**: When blue cards are split (one in 1–3, one in 4–6), the left blue card moves to position 3, and the right blue card moves to position 5.  
    *(Observed in step 5: B33 moved from 4 → 3, B80 from 6 → 5.)*

- **K2 (G - Green):**
  - **BOTH_RIGHT**: When both green cards are in positions 4–6, they swap to positions 2 and 3 (left half).  
    *(Observed in step 3: G74 and G80 moved from 5 → 2 and 4 → 3, respectively.)*

- **K3 (R - Red):**
  - **SPLIT**: When red cards are split (one in 1–3, one in 4–6), the right red card moves to position 5. The left red card remains in its position.  
    *(Observed in steps 1 and 4: R20 moved from 6 → 5; R62 stayed in 3 and 1, respectively.)*

**Unresolved Cases:**
- **K3 (R):** No evidence for **BOTH_LEFT** or **BOTH_RIGHT** scenarios.  
- **K1 (B) and K2 (G):** No evidence for **BOTH_RIGHT** (K1) or **SPLIT** (K2) scenarios.

**Applicability:**
- The rules apply to the observed cases in trajectory **H10**. Other possibilities (e.g., K3 with both red cards in the same half) are untested and should be verified in future trials.
