---
name: state-prediction-q03-h11
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Supported Rules:**

1. **K1 (Green):**  
   - *If both green cards are SPLIT (one in positions 1–3, one in 4–6), swap positions 1 and 3.*  
     - Observed in **H11** steps 1 and 3.  
     - Example: `[R12, G96, R35, G95, B68, B46]` → `[R35, G96, R12, G95, B68, B46]`.

2. **K2 (Red):**  
   - *If both red cards are BOTH_LEFT (positions 1–3), move the first red to position 2 and the third red to position 4.*  
     - Observed in **H11** step 4.  
     - Example: `[R12, G95, R35, G96, B68, B46]` → `[B46, R12, G95, R35, G96, B68]`.  
   - *If red cards are SPLIT (one in 1–3, one in 4–6), move the left red to position 3.*  
     - Observed in **H11** step 5.  
     - Example: `[B46, R12, G95, R35, G96, B68]` → `[G95, B46, R12, R35, G96, B68]`.  
     - **Unconfirmed**: Only one example exists for this case.

3. **K3 (Blue):**  
   - *If both blue cards are BOTH_RIGHT (positions 4–6), swap positions 2 and 4.*  
     - Observed in **H11** step 2.  
     - Example: `[R35, G96, R12, G95, B68, B46]` → `[R35, G95, R12, G96, B68, B46]`.

**Unresolved Cases:**  
- **K2 (Red):** The SPLIT case rule (moving left red to position 3) is untested in other trajectories.  
- **K3 (Blue):** No observations for cases where blue is BOTH_LEFT or SPLIT.  

**Terminal Outcome:**  
The goal state was reached in **H11** using the above rules, confirming their applicability in this instance.
