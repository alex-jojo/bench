---
name: state-prediction-q02-h13
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**

- **K2 (G):**
  - **BOTH_LEFT**: Swap positions **2 ↔ 6** when both G cards are in positions 1–3.  
    *Evidence: Trajectory H13, steps 3 and 5.*  
  - **SPLIT**: Swap positions **3 ↔ 6** when one G is in positions 1–3 and the other in 4–6.  
    *Evidence: Trajectory H13, step 3.*  

- **K3 (R):**
  - **SPLIT**: Move the rightmost R card to position **6**, and the card immediately before it (position 4 or 5) moves to the previous position of the R.  
    *Evidence: Trajectory H13, steps 1, 2, and 6.*  

**Unresolved Cases:**
- **K3 (R):** No observed behavior for **BOTH_LEFT** or **BOTH_RIGHT** branches (both R cards in the same half).  
- **K1 (B):** No evidence provided for its rearrangement rules.  

**Applicability:**  
- Apply the above rules for K2 and K3 based on the branch determined by the positions of their assigned colors (G for K2, R for K3).  
- Avoid assuming rules for untested branches (e.g., K3’s BOTH_LEFT/BOTH_RIGHT).  

**Cited Trajectory:**  
- H13: Observed transitions confirm the rules for K2 and K3 in SPLIT and BOTH_LEFT cases.  

**Note:** The trajectory does not test all possible branches for K3 or K1, so their full behavior remains uncertain.
