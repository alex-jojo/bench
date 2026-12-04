---
name: state-prediction-q02-h02
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Key Rules Observed:**

- **K1 (B):**  
  - **BOTH_LEFT** (both B cards in positions 1–3): Swap the rightmost B with the first R in the right half.  
    *Example:* Trajectory H02 Step 2: B89 (pos 2) swapped with R26 (pos 5).  
  - **SPLIT** (one B in left, one in right): Move the left B to the front.  
    *Example:* Trajectory H02 Step 3: B24 (pos 3) moved to pos 1.  
  - **BOTH_RIGHT** (both B cards in positions 4–6): Swap the two B cards and move them to the left.  
    *Example:* Trajectory H02 Step 5: B24 (pos 4) and B89 (pos 5) swapped to pos 3 and 4.  

- **K2 (G):**  
  - **BOTH_LEFT** (both G cards in positions 1–3): Move the rightmost G to the end.  
    *Example:* Trajectory H02 Step 1: G50 (pos 2) moved to pos 6.  
  - **SPLIT** (one G in left, one in right): Move the right G to position 3.  
    *Example:* Trajectory H02 Step 4: G50 (pos 6) moved to pos 3.  
  - **BOTH_RIGHT** (untested).  

- **K3 (R):**  
  - **SPLIT** (one R in left, one in right): Move the right R to position 4 and the last card to the end.  
    *Example:* Trajectory H02 Step 6: R26 (pos 5) moved to pos 4; B89 (pos 6) moved to pos 6.  
  - **BOTH_LEFT/RIGHT** (untested).  

**Supported by:**  
- Trajectory H02 Steps 1–6.  
- Terminal reward of 1 confirms goal reached.  

**Unresolved Cases:**  
- **K2 (G):** Effects for **BOTH_RIGHT** are untested.  
- **K3 (R):** Effects for **BOTH_LEFT** and **BOTH_RIGHT** are untested.  
- **K1 (B):** SPLIT behavior may require further validation (e.g., whether moving the left B to front is consistent across cases).  

**Note:** A single trajectory cannot confirm universal rules, but these patterns align with the observed transitions.
