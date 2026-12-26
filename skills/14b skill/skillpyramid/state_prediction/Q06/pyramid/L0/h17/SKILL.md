---
name: state-prediction-q06-h17
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**

- **K1 (G):**  
  - **BOTH_LEFT** (both G cards in positions 1–3):  
    Apply permutation `[1,3,4,5,6,2]`.  
    *Observed in H17 steps 2 and 3.*

- **K2 (B):**  
  - **BOTH_RIGHT** (both B cards in positions 4–6):  
    Apply permutation `[1,6,3,4,5,2]`.  
    *Observed in H17 step 5.*  
  - **SPLIT** (one B card in positions 1–3, one in 4–6):  
    Apply permutation `[2,3,4,5,6,1]`.  
    *Observed in H17 step 6.*

- **K3 (R):**  
  - **SPLIT** (one R card in positions 1–3, one in 4–6):  
    Apply permutation `[6,1,2,3,4,5]`.  
    *Observed in H17 step 1.*

---

**Unresolved Cases:**  
- K1 with **BOTH_RIGHT** or **SPLIT** (no evidence).  
- K2 with **BOTH_LEFT** (no evidence).  
- K3 with **BOTH_LEFT** or **BOTH_RIGHT** (no evidence).  

**Trajectory Evidence:**  
- H17 confirms the rules for K1 (BOTH_LEFT), K2 (BOTH_RIGHT, SPLIT), and K3 (SPLIT).  
- Unobserved branches remain untested and cannot be ruled out.  

**Applicability:**  
Use the supported rules for the tested branches. Avoid assuming effects for untested cases.
