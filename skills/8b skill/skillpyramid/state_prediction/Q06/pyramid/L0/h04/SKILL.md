---
name: state-prediction-q06-h04
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
- **K1 (G)**:
  - **BOTH_LEFT**: Swap the two G cards.  
    *Example*: Initial G positions 2 & 3 → swapped to 2 & 4 (step 2).
  - **SPLIT**: No change.  
    *Example*: G cards at 2 & 4 (split) → queue unchanged (step 3).

- **K2 (B)**:
  - **SPLIT**: Move the left B card to position 5 (end of right half).  
    *Example*: B cards at 1 & 6 → B62 moves to 5 (step 1).
  - **BOTH_RIGHT**: Move the right B card to position 2 (left half).  
    *Example*: B cards at 5 & 6 → B42 moves to 2 (step 4).

- **K3 (R)**:
  - **BOTH_LEFT**: Move the left R card to position 5 (end of right half).  
    *Example*: R cards at 1 & 3 → R34 moves to 5 (step 5).

### Unresolved Cases
- **K1 (G)**:
  - **BOTH_RIGHT**: Untested. No evidence from trajectory.
  - **SPLIT**: Ambiguous (step 3 shows no change, but may vary).
- **K2 (B)**:
  - **BOTH_LEFT**: Untested. No example in trajectory.
- **K3 (R)**:
  - **SPLIT**: Untested. No example in trajectory.
  - **BOTH_RIGHT**: Untested. No example in trajectory.

### Observations
- The rules are derived from observed transitions in the trajectory.  
- Some cases (e.g., K1 split) show no effect, but this may not generalize.  
- The terminal reward of 0 indicates the goal state was not achieved within the budget, but the rules are validated via intermediate steps.  
```
