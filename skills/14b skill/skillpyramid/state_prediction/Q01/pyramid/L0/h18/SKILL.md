---
name: state-prediction-q01-h18
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K1 (R)**: When both R cards are in the **right half** (positions 4–6), **move the leftmost R card in the right half to the end**.  
  - *Evidence*: Step 2 (trajectory H18): R66 (pos 4) → end, R28 (pos 5) shifts left.  

- **K2 (B)**:  
  - When both B cards are in the **left half** (positions 1–3), **move the rightmost B card in the left half to the end**.  
    - *Evidence*: Step 3 (trajectory H18): B89 (pos 2) → end, others shift left.  
  - When B cards are **split** (one in left, one in right), **swap the two B cards**.  
    - *Evidence*: Step 4 (trajectory H18): B65 (pos 1) ↔ B89 (pos 6).  

- **K3 (G)**: When both G cards are **split** (one in left, one in right), **move the right G card to the end**.  
  - *Evidence*: Steps 1 and 5 (trajectory H18): G8 (pos 5/4) → end, others shift left.  

**Unresolved Cases:**  
- No evidence for K1 (R) in **BOTH_LEFT** or **SPLIT** scenarios.  
- No evidence for K3 (G) in **BOTH_LEFT** or **BOTH_RIGHT** scenarios.  

**Applicability:**  
Use the above rules for observed cases. Avoid assuming behavior for untested configurations (e.g., K1 with R cards split, K3 with G cards both in the left/right).  

**Trajectory Cited:** H18.
