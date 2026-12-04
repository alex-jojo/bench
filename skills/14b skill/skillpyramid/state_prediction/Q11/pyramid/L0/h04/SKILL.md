---
name: state-prediction-q11-h04
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Observed Rules:**
- **K2 (G):** When both G cards are *split* (one in left half, one in right half), **swap positions 4 and 6** (confirmed in steps 1 and 3).  
- **K3 (B):** When both B cards are in the *left half* (positions 1–3), **swap positions 1 and 4** (confirmed in step 2).  
- **K1 (R):** When both R cards are *split*, **swap positions 1 and 3** (confirmed in steps 4 and 7).  

**Unresolved Cases:**
- **K2 (G):** The effect when G cards are split in other configurations (e.g., positions 1 and 6 in step 6) is untested.  
- **K3 (B):** The effect when B cards are *split* or in the *right half* is untested.  
- **K1 (R):** The effect when R cards are in the *left/right halves* or *both split* is untested.  

**Evidence:**
- Trajectory **H04** confirms the above rules for the tested cases (steps 1–3, 2, 4, 7).  
- The terminal reward of **1** indicates the rules successfully achieved the goal within the budget.  

**Alternative Explanations:**  
Other rearrangement rules (e.g., rotating halves, swapping different positions) are not ruled out by the data but are not supported by the observed transitions.  

**Applicability:**  
Apply the confirmed rules for their specific conditions. Avoid assumptions about untested scenarios.
