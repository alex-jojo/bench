---
name: state-prediction-q05-h18
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Supported Rules:**

- **K1 (Blue):**  
  When both blue cards are in the **right half** (positions 4–6), pressing K1 swaps the **first blue card** (position 4) with **position 1**.  
  *Evidence:* Step 3 of trajectory H18 (before: [G25, G19, R69, B10, B72, R86]; after: [B10, G25, G19, R69, B72, R86]).

- **K3 (Green):**  
  - If both green cards are in the **right half** (positions 4–6), pressing K3 swaps the **first green card** (position 4) with **position 1**.  
    *Evidence:* Step 1 of H18 (before: [B72, R69, B10, G19, G25, R86]; after: [G19, R69, B10, B72, G25, R86]).  
  - If both green cards are in the **left half** (positions 1–3), pressing K3 swaps the **second green card** (position 3) with **position 6**.  
    *Evidence:* Step 4 of H18 (before: [B10, G25, G19, R69, B72, R86]; after: [B10, G19, R69, B72, R86, G25]).  
  - If green cards are **split** (one in left, one in right), pressing K3 swaps the two green cards.  
    *Evidence:* Step 2 of H18 (before: [G19, R69, B10, B72, G25, R86]; after: [G25, G19, R69, B10, B72, R86]).

**Unresolved Cases:**  
- **K2 (Red):** No observations in H18; behavior is untested.  
- **K1 (Blue) with split blues:** Not observed in H18.  
- **K3 (Green) with split greens in other configurations:** Only one split case tested (step 2).  

**Applicability:**  
This skill applies to the observed conditions in trajectory H18. Alternative explanations (e.g., different positions for swaps) remain possible without additional data.
