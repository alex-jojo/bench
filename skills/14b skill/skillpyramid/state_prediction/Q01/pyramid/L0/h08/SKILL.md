---
name: state-prediction-q01-h08
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**  
  - *When both red cards are split (one in positions 1–3, one in 4–6):*  
    Move the red card in the **second half** (positions 4–6) to the **front** (position 1).  
    *(Observed in steps H08-1 and H08-3.)*

- **K2 (Blue):**  
  - *When both blue cards are split (one in positions 1–3, one in 4–6):*  
    Swap the blue cards in **positions 3 and 4**.  
    *(Observed in step H08-4.)*

- **K3 (Green):**  
  - *When both green cards are in the **right half** (positions 4–6):*  
    Swap the green cards in **positions 5 and 6**.  
    *(Observed in step H08-2.)*

**Applicability:**  
- These rules apply to the specific branches observed in trajectory H08.  
- **Unresolved cases:**  
  - K1 behavior for *BOTH_LEFT* or *BOTH_RIGHT* (no evidence).  
  - K2 behavior for *BOTH_LEFT* or *BOTH_RIGHT* (no evidence).  
  - K3 behavior for *SPLIT* or *BOTH_LEFT* (no evidence).  

**Trajectory Evidence:**  
- H08-1: K1 (split) → move right red (R82) to front.  
- H08-2: K3 (BOTH_RIGHT) → swap green cards (G54/G84).  
- H08-3: K1 (split) → move right red (R45) to front.  
- H08-4: K2 (split) → swap blue cards (B4/B58).  

**Note:** A single example does not confirm universal rules; these are provisional based on observed outcomes.
