---
name: state-prediction-q08-h02
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**
- **K1 (G):**
  - **SPLIT:** When both G cards are in positions 1-3 and 4-6, the left G moves to position 5, and the right G remains in position 6. *(Observed in H02 step 2)*
  - **BOTH_LEFT:** When both G cards are in positions 1-3, the right G moves to position 6. *(Observed in H02 step 6)*

- **K2 (R):**
  - **BOTH_LEFT:** When both R cards are in positions 1-3, they move to positions 2 and 4. *(Observed in H02 step 3)*
  - **BOTH_RIGHT:** When both R cards are in positions 4-6, positions 3 and 5 swap. *(Observed in H02 step 5)*

- **K3 (B):**
  - **SPLIT:** When B cards are split (one in 1-3, one in 4-6), the right B moves to position 1, and the left B moves to position 3. *(Observed in H02 step 1)*
  - **BOTH_LEFT:** When both B cards are in positions 1-3, positions 2 and 6 swap. *(Observed in H02 step 4)*

**Applicability:**  
These rules apply to the observed cases in trajectory H02. The same key and branch always use the same rearrangement rule (e.g., K3 SPLIT always swaps B cards to positions 1 and 3).

**Unresolved Cases:**  
- No evidence for K1/BOTH_RIGHT, K2/SPLIT, or K3/BOTH_RIGHT.  
- A single example cannot confirm these rules are universal; further testing is needed.  

**Citations:**  
- H02 steps 1–6 demonstrate the rules for K1, K2, and K3 in SPLIT/BOTH_LEFT cases.  
- No terminal reward achieved, but intermediate steps confirm partial rule validity.
