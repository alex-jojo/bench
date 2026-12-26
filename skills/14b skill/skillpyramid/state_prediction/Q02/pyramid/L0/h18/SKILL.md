---
name: state-prediction-q02-h18
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**
- **K1 (B):** When both B cards are in the **right half** (positions 4–6), the queue rearranges as `[1, 2, 4, 5, 6, 3]` (positions 3 and 6 swap, 4 and 5 shift).  
  *Observed in H18 step 1.*  

- **K2 (G):**  
  - **BOTH_RIGHT (positions 4–6):** Rearranges as `[5, 1, 2, 3, 4, 6]` (move G from position 5 to 1, shift others right).  
    *Observed in H18 steps 3–5.*  
  - **SPLIT (one G in left, one in right):** Swaps positions 3 and 6: `[1, 2, 6, 4, 5, 3]`.  
    *Observed in H18 step 6.*  

- **K3 (R):**  
  - **BOTH_LEFT (positions 1–3):** Rearranges as `[3, 1, 2, 4, 5, 6]` (rotate first three positions).  
    *Observed in H18 steps 2–3.*  
  - **BOTH_RIGHT (positions 4–6):** Rearranges as `[4, 2, 3, 1, 5, 6]` (swap positions 1 and 4).  
    *Observed in H18 step 7.*  

**Unresolved Cases:**  
- **K1 (B):** No evidence for **BOTH_LEFT** or **SPLIT** branches.  
- **K3 (R):** No evidence for **SPLIT** branch.  

**Applicability:**  
Use the above rules for the observed branches. Avoid assuming behavior for untested cases (e.g., K1 with split B cards).  

**Trajectory Evidence:**  
- H18 steps 1–7 confirm the rules for K1 (BOTH_RIGHT), K2 (BOTH_RIGHT/SPLIT), and K3 (BOTH_LEFT/BOTH_RIGHT).  
- Terminal reward = 1 confirms successful application of these rules.
