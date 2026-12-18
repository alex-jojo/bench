---
name: state-prediction-q04-h08
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with Reuse
---

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
1. **K3 (Blue)**:
   - **BOTH_LEFT**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: BOTH_LEFT case for K3 | provides: move right Blue card to position 6]
   - **Applicability**: Observed in step 1 (initial positions 2 and 4 → after positions 2 and 6).

2. **K1 (Red)**:
   - **SPLIT**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: SPLIT case for K1 | provides: move right Red card to position 4]
   - **Applicability**: Observed in step 2 (initial positions 1 and 5 → after positions 1 and 4).

3. **K2 (Green)**:
   - **SPLIT**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: SPLIT case for K2 | provides: move right Green card to position 3]
   - **Applicability**: Observed in step 3 (initial positions 3 and 6 → after positions 5 and 6).

## Unresolved Cases
- **K2 (Green)**: When both Green cards are in the right half (BOTH_RIGHT), the rule is untested. Trajectory H08 does not provide evidence for this scenario.
- **K3 (Blue)**: When both Blue cards are in the right half (BOTH_RIGHT), the rule is untested. Trajectory H08 does not provide evidence for this scenario.
- **K1 (Red)**: When both Red cards are in the right half (BOTH_RIGHT), the rule is untested. Trajectory H08 does not provide evidence for this scenario.

## Observations
- The rules are derived from the trajectory H08, where key presses resulted in specific swaps based on the initial positions of the color cards.
- The terminal reward (0) indicates the goal was not reached within the budget, but the intermediate steps validate the rules for the observed cases.
