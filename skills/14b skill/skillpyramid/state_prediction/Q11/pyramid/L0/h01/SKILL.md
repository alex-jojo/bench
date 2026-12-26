---
name: state-prediction-q11-h01
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**
- **K1 (R):**  
  - **BOTH_RIGHT** (both R cards in positions 4–6): Rearrange using order `[1,5,3,4,2,6]` (e.g., step 3: swapped positions 2 and 5).  
- **K2 (G):**  
  - **BOTH_RIGHT** (both G cards in positions 4–6): Rearrange using order `[2,3,4,5,6,1]` (e.g., step 1: shifted first two elements to the end).  
  - **SPLIT** (one G card in positions 1–3, one in 4–6): Rearrange using order `[1,2,3,6,5,4]` (e.g., step 5: swapped positions 4 and 6).  
- **K3 (B):**  
  - **BOTH_LEFT** (both B cards in positions 1–3): Rearrange using order `[4,2,3,1,5,6]` (e.g., step 2: swapped positions 1 and 4).  
  - **BOTH_RIGHT** (both B cards in positions 4–6): Rearrange using order `[1,2,6,4,5,3]` (e.g., step 4: swapped positions 3 and 6).  

**Applicability:**  
These rules align with the trajectory H01, which successfully used each key and branch combination to reach the goal. The observed transitions confirm the rearrangement patterns for all tested branches.  

**Unresolved Cases:**  
No untested branches are identified in this trajectory. All possible branches (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key are covered by the steps in H01.  

**Cited Trajectory:**  
- **H01:** Steps 1–5 demonstrate the rules for K1, K2, and K3 across all branches.
