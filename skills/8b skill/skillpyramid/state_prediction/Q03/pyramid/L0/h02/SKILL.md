---
name: state-prediction-q03-h02
description: |
  Skill: Rearrangement Rules for Key Presses
---

```markdown
## Skill: Rearrangement Rules for Key Presses

### Supported Rules
- **K1 (Green)**:
  - **BOTH_LEFT**: Shift both cards to the right by one position.  
    *Example*: Positions 2 & 3 → 3 & 4 (Trajectory H02, Step 2).
  - **SPLIT**: Move the left card to position 1, leaving the right card unchanged.  
    *Example*: Positions 3 & 4 → 1 & 4 (Trajectory H02, Step 3).

- **K2 (Red)**:
  - **BOTH_RIGHT**: Move the second card (position 6) to position 2, leaving the first (position 5) unchanged.  
    *Example*: Positions 5 & 6 → 5 & 2 (Trajectory H02, Step 4).

- **K3 (Blue)**:
  - **BOTH_LEFT**: Move the second card (position 3) to position 5, leaving the first (position 1) unchanged.  
    *Example*: Positions 1 & 3 → 1 & 5 (Trajectory H02, Step 1).

### Applicability
- Rules apply only to the observed cases in the trajectory. Untested scenarios (e.g., **BOTH_RIGHT** for K1, **SPLIT** for K2, or **BOTH_LEFT** for K2) require further validation.

### Unresolved Cases
- **K1 (Green)**: **BOTH_RIGHT** or **SPLIT** with different card positions.
- **K2 (Red)**: **SPLIT** or **BOTH_LEFT** scenarios.
- **K3 (Blue)**: **BOTH_RIGHT** or **SPLIT** configurations.

### Evidence
- Trajectory H02 confirms the rules for the observed cases. The terminal reward of 0 indicates the goal was not reached within the budget, but the steps provide critical insights into the key effects.
```
