---
name: state-prediction-q07-h10
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**

- **K1 (B):**  
  - **BOTH_LEFT** (both blue cards in positions 1–3):  
    Move the first card of the right half (position 4) to the front, then shift the original first three cards to positions 2–4.  
    *Observed in steps 2 and 3 of trajectory H10.*  

  - **BOTH_RIGHT** (both blue cards in positions 4–6):  
    Swap positions 2 and 4.  
    *Observed in step 5 of trajectory H10 (unconfirmed due to limited data).*  

- **K2 (R):**  
  - **SPLIT** (one red card in 1–3, one in 4–6):  
    Move the first card of the second half (position 5) to the front, then shift the original first three cards to positions 2–4.  
    *Observed in steps 1 and 6 of trajectory H10.*  

**Unresolved Cases:**  
- **K3 (G):** No consistent rule identified for **SPLIT** (green cards split between halves). The single example (step 4 of H10) swapped positions 3 and 6, but this may not generalize.  
- **K1 (B):** **BOTH_RIGHT** rule is unconfirmed (only one example).  

**Applicability:**  
- Rules for **K1 (BOTH_LEFT)** and **K2 (SPLIT)** are strongly supported by multiple observations.  
- **K3 (SPLIT)** and **K1 (BOTH_RIGHT)** require further testing.  

**Trajectory Evidence:**  
- H10 steps 1–6 demonstrate the above patterns, but incomplete data limits certainty for K3 and K1 (BOTH_RIGHT).  

**Note:** Avoid assuming always/never rules for unresolved cases.
