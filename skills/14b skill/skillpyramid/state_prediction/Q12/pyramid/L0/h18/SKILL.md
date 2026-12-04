---
name: state-prediction-q12-h18
description: |
  **Provisional Skill for Instance Q12**
---

**Provisional Skill for Instance Q12**  
- **K1 (B)**:  
  - **BOTH_RIGHT**: When both B cards are in positions 4–6, pressing K1 moves the rightmost B left by 1 and the other B right by 1 (observed in step 1 of H18: B24[4] → 3, B83[5] → 4).  
  - **SPLIT**: When B cards are split (one in left, one in right), pressing K1 swaps the left B with the first card in the left half and the right B with the first card in the right half (observed in step 4 of H18: B83[1] ↔ G13[5], B24[4] ↔ R64[4]).  

- **K3 (R)**:  
  - **BOTH_LEFT**: When both R cards are in positions 1–3, pressing K3 swaps them with the next two cards in the left half (observed in step 2 of H18: R64[1], R47[2] ↔ B24[3]).  
  - **SPLIT**: When R cards are split, pressing K3 swaps the right R with the first card in the right half (observed in step 6 of H18: R64[4] ↔ G42[6]).  

- **K2 (G)**:  
  - **BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K2 swaps the first two cards in the left half (observed in step 3 of H18: B24[1], R64[2] ↔ B83[3]).  

**Unresolved Cases**:  
- No evidence for **K1 (BOTH_LEFT)** or **K2 (SPLIT)** effects.  
- **K3 (BOTH_RIGHT)** and **K2 (LEFT/OTHER)** remain untested.  

**Caveat**: These rules apply to the observed transitions in H18. Other scenarios may require further testing.
