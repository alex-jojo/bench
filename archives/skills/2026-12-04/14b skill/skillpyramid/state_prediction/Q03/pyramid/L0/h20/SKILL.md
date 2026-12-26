---
name: state-prediction-q03-h20
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Key Behavior Rules (Observed from Trajectory H20):**

1. **K1 (G):**  
   - **BOTH_RIGHT (positions 4–6):** Swap positions **2 ↔ 3**.  
     *Evidence:* In step 3, both G cards were in positions 4 and 5. Pressing K1 swapped R37 (pos 2) and R9 (pos 3), resulting in `[B15, R9, G64, G52, B83, R37]`.

2. **K2 (R):**  
   - **BOTH_LEFT (positions 1–3):** Swap positions **1 ↔ 6** and **2 ↔ 5**.  
     *Evidence:* In step 2, both R cards were in positions 1 and 2. Pressing K2 swapped R37 (pos 1) with B15 (pos 6) and R9 (pos 2) with B83 (pos 5), yielding `[B15, R37, R9, G64, G52, B83]`.

3. **K3 (B):**  
   - **BOTH_RIGHT (positions 4–6):** Swap positions **2 ↔ 4**.  
     *Evidence:* In step 1, both B cards were in positions 5 and 6. Pressing K3 swapped G52 (pos 2) with R9 (pos 4), resulting in `[R37, R9, G64, G52, B83, B15]`.  
   - **SPLIT (one in left, one in right):** Swap the left B card with position **1**, and the right B card with position **6**.  
     *Evidence:* In step 4, B15 (pos 1) and B83 (pos 5) were split. Pressing K3 swapped B15 to pos 6 and R9 (pos 2) to pos 1, yielding `[R9, G64, G52, B83, R37, B15]`.

**Unresolved Cases:**  
- **K1 (G):** No evidence for **BOTH_LEFT** or **SPLIT** scenarios.  
- **K2 (R):** No evidence for **BOTH_RIGHT** or **SPLIT** scenarios.  
- **K3 (B):** No evidence for **BOTH_LEFT** scenarios.  

**Applicability:**  
Apply the above rules for the observed cases. Avoid assuming untested scenarios (e.g., K1 with split G cards). Use trajectory H20's transitions to guide future actions.
