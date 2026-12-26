---
name: state-prediction-q10-h16
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Supported Rules:**

- **K1 (G):**  
  - *If the two G cards are split (one in positions 1–3, one in 4–6), swap the first card (position 1) with the first G in the first half.*  
  - **Evidence:** Trajectory H16, Step 1: Initial queue `[R77, B52, G61, R60, B64, G87]` → After K1: `[G61, B52, R77, R60, B64, G87]`. G61 (position 3) and G87 (position 6) were split; K1 swapped position 1 (R77) with position 3 (G61).

- **K2 (B):**  
  - *If both B cards are in the left (positions 1–3), swap positions 3 and 5.*  
  - *If split (one in left, one in right), swap positions 2 and 6.*  
  - **Evidence:**  
    - Step 3: `[B64, G61, B52, R77, R60, G87]` → After K2: `[B64, G61, R60, R77, B52, G87]`. B64 (position 1) and B52 (position 3) were both left → swapped positions 3 (B52) and 5 (R60).  
    - Step 6: `[B52, G87, G61, R60, R77, B64]` → After K2: `[B52, G61, R60, R77, B64, G87]`. B52 (position 1) and B64 (position 6) were split → swapped positions 2 (G87) and 6 (B64).

- **K3 (R):**  
  - *If split (one in left, one in right), swap positions 1 and 5.*  
  - *If both in the right (positions 4–6), swap positions 2 and 6.*  
  - **Evidence:**  
    - Step 2: `[G61, B52, R77, R60, B64, G87]` → After K3: `[B64, G61, B52, R77, R60, G87]`. R77 (position 3) and R60 (position 4) were split → swapped positions 1 (G61) and 5 (B64).  
    - Step 5: `[B52, B64, G61, R60, R77, G87]` → After K3: `[B52, G87, G61, R60, R77, B64]`. R60 (position 4) and R77 (position 5) were both right → swapped positions 2 (B64) and 6 (G87).

**Unresolved Cases:**  
- No evidence for K1 when both G cards are in the left or right.  
- No evidence for K3 when both R cards are in the left.  
- No evidence for K2 when both B cards are in the right.  

**Applicability:**  
The rules above are supported by the trajectory H16. Other cases remain untested and may have different effects. Always verify with new observations.
