---
name: state-prediction-q10-h02
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Supported Rules:**
- **K1 (G):**  
  - *When G cards are SPLIT (one in left 1-3, one in right 4-6):* Swap positions **1 ↔ 3**.  
  - *Evidence:* Trajectory H02, steps 4 and 5 (G17 in position 3, G2 in 6 → swapped to G2 in 1, G17 in 4).

- **K2 (B):**  
  - *When B cards are BOTH_RIGHT (both in 4-6):* Swap positions **1 ↔ 4**.  
  - *Evidence:* Trajectory H02, step 1 (B23 in 4, B59 in 5 → swapped to B23 in 1, G17 in 4).

- **K3 (R):**  
  - *When R cards are SPLIT (one in left 1-3, one in right 4-6):* Swap positions **1 ↔ 5**.  
    - *Evidence:* Trajectory H02, step 2 (R38 in 3, R85 in 4 → B23 in 1 swapped with B59 in 5).  
  - *When R cards are BOTH_RIGHT (both in 4-6):* Swap positions **2 ↔ 6**.  
    - *Evidence:* Trajectory H02, step 3 (R38 in 4, R85 in 5 → B23 in 6 swapped with G2 in 2).

**Unresolved Cases:**  
- **K1 (G):** Effects for *BOTH_LEFT* (both Gs in 1-3) or *BOTH_RIGHT* (both Gs in 4-6) are untested.  
- **K3 (R):** Effects for *BOTH_LEFT* (both Rs in 1-3) are untested.  
- **K2 (B):** Effects for *SPLIT* (one B in 1-3, one in 4-6) or *BOTH_LEFT* are untested.  

**Applicability:**  
Use the above rules for the observed cases. Avoid assuming behavior for untested scenarios.
