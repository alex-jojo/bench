---
name: state-prediction-q11-h15
description: |
  Skill: Q11 Key Press Rearrangement Rules
---

### Skill: Q11 Key Press Rearrangement Rules

**Supported Rules:**

1. **K1 (Red):**
   - **SPLIT (one red in positions 1-3, one in 4-6):** Rotate the first three positions left (e.g., `[A, B, C]` → `[C, A, B]`).  
     *Observed in H15 step 1: G77, R97, G39 → G39, G77, R97.*
   - **BOTH_RIGHT (both reds in positions 4-6):** Swap positions 2 and 5.  
     *Observed in H15 step 3: G39 (pos 2) ↔ B19 (pos 5).*

2. **K2 (Green):**
   - **BOTH_LEFT (both greens in positions 1-3):** Move the first card to the end (e.g., `[A, B, C, D, E, F]` → `[B, C, D, E, F, A]`).  
     *Observed in H15 step 2: G39 (pos 1) moved to end.*

3. **K3 (Blue):**
   - **BOTH_LEFT (both blues in positions 1-3):** Swap positions 1 and 4.  
     *Observed in H15 step 4: B91 (pos 1) ↔ R97 (pos 4).*

**Unresolved Cases:**  
- K2's behavior for **SPLIT** or **BOTH_RIGHT** green cards is untested.  
- K1's behavior for **BOTH_LEFT** red cards is untested.  
- K3's behavior for **SPLIT** or **BOTH_RIGHT** blue cards is untested.  

**Citations:**  
- H15 steps 1–4 confirm the above rules.  
- The terminal reward of 0 indicates the goal was not reached, but intermediate steps validate the observed rules.
