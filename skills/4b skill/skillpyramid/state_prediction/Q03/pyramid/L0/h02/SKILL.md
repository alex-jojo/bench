---
name: state-prediction-q03-h02
description: |
  Skill: Key Rearrangement Rules for K1, K2, K3
---

```markdown
# Skill: Key Rearrangement Rules for K1, K2, K3

## Supported Rules
1. **K1 (Green)**:
   - **BOTH_LEFT**: Swap the two Green cards with the two Red cards in the right half (positions 4-6).
   - **SPLIT**: Move the left Green card to the front (position 1), and the right Green card remains in its position.

2. **K2 (Red)**:
   - **BOTH_RIGHT**: Swap the two Red cards with the two leftmost cards (positions 1-3).

3. **K3 (Blue)**:
   - **BOTH_LEFT**: Swap the two Blue cards with the two Red cards in the right half (positions 4-6).

## Applicability
- **K1**: Applied in steps 2 and 3 (BOTH_LEFT and SPLIT).
- **K2**: Applied in step 4 (BOTH_RIGHT).
- **K3**: Applied in step 1 (BOTH_LEFT).

## Unresolved Cases
- **K2 (Red)**: No trajectory shows split or BOTH_LEFT cases.
- **K3 (Blue)**: No trajectory shows split or BOTH_LEFT cases beyond the initial step.

## Evidence from Trajectories
- **H02**: The rules explain the observed movements in all recorded steps. For example, K1's split case (step 3) moves the left Green card to the front, aligning with the rule. K2's BOTH_RIGHT case (step 4) swaps Red cards with left cards, as seen in the after state.

## Notes
- The rules are derived from the provided trajectories and assume consistent behavior across all cases. Untested scenarios (e.g., split for K2/K3) remain unresolved and require further evidence.
```
