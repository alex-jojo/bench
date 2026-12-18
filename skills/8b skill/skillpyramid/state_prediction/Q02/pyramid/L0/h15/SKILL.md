---
name: state-prediction-q02-h15
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
1. **K1 (Blue)**:
   - **BOTH_LEFT**: Swaps green cards in the right half (positions 4-6).
   - **BOTH_RIGHT**: Not observed in this trajectory.
   - **SPLIT**: Not observed in this trajectory.

2. **K2 (Green)**:
   - **SPLIT**: Swaps blue cards in the right half (positions 4-6).
   - **BOTH_LEFT**/**BOTH_RIGHT**: Not observed in this trajectory.

3. **K3 (Red)**:
   - **SPLIT**: Swaps green cards in the right half (positions 4-6).
   - **BOTH_LEFT**/**BOTH_RIGHT**: Not observed in this trajectory.

## Observations
- **K1 (Blue)** in **BOTH_LEFT** (step 3 and 6) consistently swaps green cards in the right half.
- **K2 (Green)** in **SPLIT** (step 2) swaps blue cards in the right half.
- **K3 (Red)** in **SPLIT** (steps 1 and 5) swaps green cards in the right half.
- **Unresolved Cases**:
  - **K1 (Blue)** in **BOTH_RIGHT** and **SPLIT**.
  - **K2 (Green)** in **BOTH_LEFT**/**BOTH_RIGHT**.
  - **K3 (Red)** in **BOTH_LEFT**/**BOTH_RIGHT**.

## Notes
- The rules are inferred from observed effects in the trajectory. Untested cases may behave differently.
- The terminal reward (reward: 1) confirms the goal was achieved, validating the rules applied in steps 3 and 6.
```
