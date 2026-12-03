---
name: state-prediction-q11-h05
description: |
  Skill: Color-Based Rearrangement Rules for Key Presses with Reuse
---

### Skill: Color-Based Rearrangement Rules for Key Presses with Reuse

**Supported Rules:**  
- **K1 (Red):**  
  [reuse skill: color-position-swap | when: BOTH_LEFT | provides: Move both cards to the right half]  
  [reuse skill: color-position-swap | when: BOTH_RIGHT | provides: Move both cards to the left half]  
  [reuse skill: color-position-swap | when: SPLIT | provides: Move right-half card to the left half]  

- **K2 (Green):**  
  [reuse skill: color-position-swap | when: BOTH_LEFT | provides: Move both cards to the right half]  
  [reuse skill: color-position-swap | when: BOTH_RIGHT | provides: Move both cards to the left half]  
  [reuse skill: color-position-swap | when: SPLIT | provides: Move right-half card to the left half]  

- **K3 (Blue):**  
  [reuse skill: color-position-swap | when: BOTH_LEFT | provides: Move both cards to the right half]  
  [reuse skill: color-position-swap | when: BOTH_RIGHT | provides: Move both cards to the left half]  
  [reuse skill: color-position-swap | when: SPLIT | provides: Move right-half card to the left half]  

**Applicability:**  
These rules apply based on the observed effects in the trajectory. For example:  
- **K3 (Blue)** in **SPLIT** (step 3) moved the right Blue card (B61) from position 4 to 3.  
- **K3 (Blue)** in **BOTH_LEFT** (step 4) moved both Blue cards to the right half.  

**Unresolved Cases:**  
- **K1 (Red)** in **BOTH_LEFT** or **BOTH_RIGHT** requires further testing.  
- **K2 (Green)** in **BOTH_LEFT** or **BOTH_RIGHT** lacks observed examples.  

**Evidence:**  
Trajectory H05 (steps 1–8) demonstrates the rules for K3 (Blue) in SPLIT and BOTH_LEFT cases. Other keys show partial patterns but lack sufficient data for confirmation.  

**Note:** The skill assumes consistent behavior for the same key and case, as per the problem statement. The terminal reward (0) indicates the trajectory did not reach the goal within the budget, but the rules are derived from intermediate steps.
