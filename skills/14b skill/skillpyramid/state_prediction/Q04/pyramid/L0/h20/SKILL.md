---
name: state-prediction-q04-h20
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Observed Rearrangement Rules:**

- **K2 (G):**
  - **BOTH_LEFT**: Swap positions 2 ↔ 4.  
    *Evidence*: Trajectory H20, step 2: G cards in positions 1-3 → swapped positions 2 (B79) and 4 (R79).  
  - **SPLIT**: Swap positions 3 ↔ 6.  
    *Evidence*: Trajectory H20, step 2: G cards split (positions 1 and 4) → swapped positions 3 (B35) and 6 (R42).  
  - **BOTH_RIGHT**: Unobserved. No evidence rules this case out.

- **K3 (B):**
  - **BOTH_LEFT**: Swap positions 1 ↔ 3.  
    *Evidence*: Trajectory H20, step 1: B cards in positions 1-2 → swapped positions 1 (B79) and 3 (G15).  
  - **BOTH_RIGHT**: Swap positions 3 ↔ 4 and 5 ↔ 6.  
    *Evidence*: Trajectory H20, step 4: B cards in positions 4-6 → swapped positions 3 (G12) ↔ 4 (B79) and 5 (R42) ↔ 6 (B35).  
  - **SPLIT**: No change.  
    *Evidence*: Trajectory H20, step 5: B cards split (positions 3 and 5) → queue unchanged.

**Unresolved Cases:**  
- K2's **BOTH_RIGHT** scenario (both G cards in positions 4-6) is untested.  
- No evidence confirms or denies whether K3's SPLIT rule applies when the B cards are in positions 2 and 5, for example.  

**Applicability:**  
Use these rules to predict queue changes for K2 and K3 based on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) of their assigned color. Prioritize tested cases; avoid assumptions about unobserved branches.
