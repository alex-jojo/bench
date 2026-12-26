---
name: state-prediction-q06-h09
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**
- **K1 (Green):**
  - **BOTH_RIGHT**: Swap positions 1 and 3.  
    *Observed in step 2: Both green cards (G23, G31) in positions 4–5 (right half). After K1, positions 1 and 3 swapped.*
  - **SPLIT**: Swap positions 4 and 6.  
    *Observed in steps 4 and 6: When green cards were split (positions 3–4 and 2–5), positions 4 and 6 swapped.*

- **K3 (Red):**
  - **BOTH_LEFT**: Swap positions 1 and 5.  
    *Observed in steps 1 and 7: Both red cards (R96, R47) in positions 2–3 (left half). After K3, positions 1 and 5 swapped.*

**Unresolved Cases:**
- **K2 (Blue):**  
  - **SPLIT** behavior is **untested**. In step 3 (blue split at positions 2–6), the action caused a complex rearrangement (positions 1–2 and 5–6 swapped, but positions 3–4 also shifted). In step 5 (blue split at positions 1–5), the action caused a full left rotation. These inconsistent outcomes suggest **no definitive rule** for K2 when split. Further data is needed to distinguish between possibilities.

**Citations:**
- **K1 rules**: Trajectory H09, steps 2, 4, 6.
- **K3 rules**: Trajectory H09, steps 1, 7.
- **K2 uncertainty**: Trajectory H09, steps 3, 5.
