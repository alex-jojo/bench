---
name: state-prediction-q06-h18
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Observed Rules:**
- **K1 (G):**
  - **SPLIT** (G in positions 1 & 4): Swap positions 4 ↔ 6.
  - **BOTH_LEFT** (G in positions 2 & 3): Swap positions 2 ↔ 6.
- **K2 (B):**
  - **BOTH_RIGHT** (B in positions 4 & 5): Swap positions 2 ↔ 6.
- **K3 (R):**
  - **BOTH_LEFT** (R in positions 2 & 3): Swap positions 1 ↔ 5.
  - **SPLIT** (R in positions 3 & 6): Swap positions 1 ↔ 6.

**Applicability:**
- Use these swaps when the color of the pressed key is in the specified configuration (BOTH_LEFT, SPLIT, or BOTH_RIGHT).  
- **Unresolved Cases:**  
  - K1 with G in **BOTH_RIGHT** (not tested).  
  - K2 with B in **SPLIT** or **BOTH_LEFT** (not tested).  
  - K3 with R in **BOTH_RIGHT** (not tested).  

**Evidence from Trajectory H18:**
- K1 (G) SPLIT (step 2): Swapped positions 4 ↔ 6.  
- K1 (G) BOTH_LEFT (step 5): Swapped positions 2 ↔ 6.  
- K2 (B) BOTH_RIGHT (step 3): Swapped positions 2 ↔ 6.  
- K3 (R) BOTH_LEFT (step 1): Swapped positions 1 ↔ 5.  
- K3 (R) SPLIT (step 4): Swapped positions 1 ↔ 6.  

**Unconfirmed Possibilities:**  
- Other configurations (e.g., K1 with G in BOTH_RIGHT) may have different effects, but no evidence rules them out.
