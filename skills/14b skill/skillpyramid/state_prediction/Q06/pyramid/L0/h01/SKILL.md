---
name: state-prediction-q06-h01
description: |
  **Skill for Q06:**
---

**Skill for Q06:**

- **K1 (G):**
  - **BOTH_RIGHT:** Rotate the left half (positions 1–3) left by one.  
    *Observed in step 2: Before [R42, B16, B41], after [B41, R42, B16].*
  - **SPLIT:** Swap the right green card with the element at position 4.  
    *Observed in step 4: Before [G64, B41, R42, B16, R98, G41], after [G64, B41, R42, G41, R98, B16].*

- **K2 (B):**
  - **BOTH_LEFT:** Move the first element of the right half (position 4) to the front, shifting the left half (positions 1–3) right by one.  
    *Observed in step 3: Before [B41, R42, B16], after [G64, B41, R42].*
  - **SPLIT:** Move the left blue card to position 2 and the right blue card to position 3.  
    *Observed in step 1: Before [B16 (pos 3), B41 (pos 4)], after [B16 (pos 2), B41 (pos 3)].*

- **K3 (R):** No observed behavior in this trajectory.

**Unresolved Cases:**  
- SPLIT scenarios for K1 and K2 are based on single observations and may not generalize.  
- K3’s behavior remains untested.  
- No evidence for **BOTH_LEFT** or **BOTH_RIGHT** for K3.  

**Applicability:**  
- Apply the above rules for K1 and K2 based on the detected card distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- Avoid assumptions about K3 unless further evidence is available.
