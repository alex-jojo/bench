---
name: state-prediction-q04-h18
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with atomic operation reuse
---

## Skill: Rearrangement Rules for Keys K1, K2, K3 with atomic operation reuse

### Supported Rules
- **K2 (G)**:  
  - **BOTH_LEFT** → Move both G cards to the right half, preserving their order.  
    *Example*: Initial positions 2 and 3 → After move to 3 and 4 (H18, Step 1).  
  - **SPLIT** → Not observed in this instance.  

- **K3 (B)**:  
  - **SPLIT** → Swap the two non-B cards in the second half.  
    *Example*: Before: G39 (4), R57 (6) → After: R57 (4), G39 (6) (H18, Step 2).  
  - **BOTH_LEFT/RIGHT** → Not observed in this instance.  

- **K1 (R)**:  
  - **SPLIT** → [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case with target color | provides: move right card to left half]  
  - **BOTH_LEFT** → No change to R cards; other cards in the second half are rearranged.  
    *Example*: Before: B24 (4), G39 (5), G7 (6) → After: G39 (4), G7 (5), B24 (6) (H18, Step 4).  

### Applicability
- Rules apply to the observed cases in the trajectory.  
- **Unresolved Cases**:  
  - K1's behavior when both R cards are in the right half.  
  - K3's action when both B cards are in the same half.  
  - K2's action for SPLIT cases.  

### Evidence
- Trajectory H18 demonstrates the rules for K2 (BOTH_LEFT), K3 (SPLIT), and K1 (SPLIT/BOTH_LEFT).  
- The terminal reward confirms the goal was achieved via these rules within the budget.
