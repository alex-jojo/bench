---
name: state-prediction-q01-h01
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Observed Rules:**

1. **K1 (R):**  
   - **When SPLIT** (one R in positions 1–3, one in 4–6):  
     Move the **right R** to position 1, and the **left R** to position 2.  
     *(Example: Step 2 of H01, where R8 [pos4] → pos1, R4 [pos1] → pos2.)*

2. **K2 (B):**  
   - **When SPLIT** (one B in positions 1–3, one in 4–6):  
     Swap the two B cards.  
     *(Example: Step 1 of H01, where B7 [pos3] ↔ B2 [pos6].)*  
   - **When BOTH_RIGHT** (both B cards in positions 4–6):  
     Move the **leftmost B** in the right half (position 4) to position 1.  
     *(Example: Step 3 of H01, where B2 [pos4] → pos1.)*

3. **K3 (G):**  
   - **When BOTH_RIGHT** (both G cards in positions 4–6):  
     Swap the two G cards.  
     *(Example: Step 4 of H01, where G3 [pos4] ↔ G6 [pos5].)*

**Unresolved Cases:**  
- **K2 (B) with BOTH_LEFT** (both B cards in positions 1–3) is untested.  
- **K1 (R) with BOTH_LEFT** or **BOTH_RIGHT** is untested.  
- **K3 (G) with SPLIT** or **BOTH_LEFT** is untested.  

**Applicability:**  
These rules apply to the observed states in trajectory H01. Other cases require further testing.  

**Citations:**  
- H01: Steps 1–4 demonstrate the effects of K1, K2, and K3 under SPLIT and BOTH_RIGHT conditions.
