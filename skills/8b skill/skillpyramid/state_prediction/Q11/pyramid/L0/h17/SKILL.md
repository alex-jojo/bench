---
name: state-prediction-q11-h17
description: |
  Skill: Rearrangement Rules for K1, K2, K3 Based on Trajectory H17
---

```markdown
# Skill: Rearrangement Rules for K1, K2, K3 Based on Trajectory H17

## Supported Rules
- **K1 (Red)**:
  - **SPLIT**: When both red cards are in split positions (one in left half, one in right), the left red card is moved to position 3.  
    *Example*: Step 3 (before: `["B54","R24","G85","R93","B90","G56"]` → after: `["G85","B54","R24","R93","B90","G56"]`). Red card at position 2 (left) moves to 3.
  - **BOTH_LEFT**: When both red cards are in the left half, the queue remains unchanged.  
    *Example*: Step 7 (before: `["R24","R93","B90","G85","B54","G56"]` → after: same). No change observed.

- **K2 (Green)**:
  - **BOTH_LEFT**: When both green cards are in the left half, they are moved to positions 2 and 4.  
    *Example*: Step 1 (before: `["G56","R24","G85","R93","B90","B54"]` → after: `["B54","G56","R24","G85","R93","B90"]`). Green cards at 1 and 3 move to 2 and 4.

- **K3 (Blue)**:
  - **SPLIT**: When blue cards are in split positions (one in left, one in right), the right blue card is moved to position 5.  
    *Example*: Step 2 (before: `["B54","G56","R24","G85","R93","B90"]` → after: `["B54","R24","G85","R93","B90","G56"]`). Blue card at 6 moves to 5.

## Unresolved Cases
- **K1 (Red)**: No observed behavior for **BOTH_RIGHT** or **SPLIT** with different configurations.
- **K2 (Green)**: No observed behavior for **BOTH_RIGHT**.
- **K3 (Blue)**: No observed behavior for **BOTH_LEFT** or **BOTH_RIGHT**.

## Notes
- Rules are derived from the trajectory's steps and terminal goal achievement.  
- Untested cases (e.g., **BOTH_RIGHT**) may behave differently, but evidence from this instance does not confirm or refute them.  
- The skill assumes consistent application of these rules for future tasks in the same instance.
```
