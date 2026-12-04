---
name: state-prediction-q06-h14
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Observed Rules:**

1. **K1 (inspects G):**  
   - **BOTH_RIGHT** (both G cards in positions 4–6):  
     Rotate the **first three cards left by one** (e.g., [A, B, C] → [B, C, A]).  
     *Evidence:* Trajectory H14, steps 1–2 (G67 and G40 in positions 4–6).

2. **K3 (inspects R):**  
   - **SPLIT** (one R in positions 1–3, one in 4–6):  
     Swap **position 1** with **position 6**.  
     *Evidence:* Trajectory H14, steps 3–4 (R37 in position 1, R21 in position 5/6).  
   - **BOTH_LEFT** (both R cards in positions 1–3):  
     Swap **position 1** with **position 5**.  
     *Evidence:* Trajectory H14, step 5 (R21 in position 1, R37 in position 3).

**Unresolved Cases:**  
- **K2 (inspects B):** No observations in this trajectory.  
- **K1/BOTH_LEFT or K1/SPLIT:** Not tested here (G cards were only in BOTH_RIGHT in H14).  
- **K3/BOTH_RIGHT:** Not tested (R cards were never both in positions 4–6).  

**Applicability:**  
Apply the above rules based on the positions of the inspected color’s cards (BOTH_LEFT, SPLIT, BOTH_RIGHT) before each key press. Unobserved cases (e.g., K2, K1/BOTH_LEFT) remain untested and should be explored in future trials.
