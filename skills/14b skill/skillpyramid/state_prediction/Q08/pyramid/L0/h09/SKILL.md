---
name: state-prediction-q08-h09
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**

- **K1 (G):**  
  - **BOTH_LEFT**: When both G cards are in positions 1–3, the right half (positions 4–6) moves to positions 3–5, and the second G card is placed at position 6.  
  - *Observed in H09 step 1: G72 (pos 2), G75 (pos 3) → G75 moved to pos 6, right half shifted left.*

- **K3 (B):**  
  - **BOTH_RIGHT**: When both B cards are in positions 4–6, swap positions 1 and 3.  
  - *Observed in H09 steps 2 and 5: B27/B23 (pos 4/5) and B23/B27 (pos 4/5) → positions 1 and 3 swapped.*

- **K2 (R):**  
  - **SPLIT**: When R cards are split (one in 1–3, one in 4–6), move the left R to position 6 and the right R to position 5.  
  - **BOTH_RIGHT**: When both R cards are in positions 4–6, move the first R to position 3 and swap B cards in positions 4 and 5.  
  - *Observed in H09 steps 3 (split) and 4 (BOTH_RIGHT): R41/R85 moved to positions 6/5 and 3/5 respectively.*

**Unresolved Cases:**  
- K1 in SPLIT or BOTH_RIGHT.  
- K3 in SPLIT.  
- K2 in BOTH_LEFT.  

**Application:**  
Use the above rules for the observed branches. For untested cases, avoid assumptions.  

**Evidence:**  
- H09 steps 1–5 demonstrate the rules for K1 (BOTH_LEFT), K3 (BOTH_RIGHT), and K2 (SPLIT and BOTH_RIGHT).  
- No contradictions in the trajectory.
