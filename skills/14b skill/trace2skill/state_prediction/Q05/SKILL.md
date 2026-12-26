---
name: q05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Key-Specific Split Clarifications

- **K1 (Blue) Split**: Front blue card (positions 1-3) moves to position 1. Back blue card (positions 4-6) moves to position 5.
- **K2 (Red) Split**: Front red card (positions 1-3) moves to position 5. Back red card (positions 4-6) moves to position 1.
- **K3 (Green) Split**: Back green card (positions 4-6) moves forward by 1 position. Front green card (positions 1-3) remains fixed in position 3 (G4 fixation).

### General Strategy Adjustments

- **Explore All Keys**: Use all keys even if their color doesn’t immediately match the goal (e.g., K3 in H14).
- **Validate Rule Consistency**: Cross-check observed transitions against cited patterns (e.g., K1/SPLIT’s 2↔5 swap) before applying rearrangements.

### Goal State Recognition
If an action produces the target configuration (e.g., ["R52", "G93", "B36", "R88", "G88", "B32"] as in H03), immediately confirm it as the solution.


## Transition rules

## Action-Specific Rearrangement Rules

Each key has deterministic rules for each branch. Apply these exactly:

### K1 (Blue)
- **BOTH_LEFT**: Swap positions 1-3 to [pos3, pos1, pos2], and swap positions 4-6 to [pos6, pos4, pos5]
- **BOTH_RIGHT**: Swap positions 4-6 to [pos6, pos4, pos5], and swap positions 1-3 to [pos2, pos3, pos1]
- **SPLIT**: Move left blue card to position 1, rotate first three cards (e.g., [A,B,C] → [B,C,A]). Move right blue card to position 5.

### K2 (Red)
- **BOTH_LEFT**: Reverse positions 1-3 (e.g., [A,B,C] → [C,B,A])
- **BOTH_RIGHT**: Reverse positions 4-6 (e.g., [X,Y,Z] → [Z,Y,X])
- **SPLIT**: Swap right red card with non-red in position 5. Leave left red card in original position (positions 1-3).

### K3 (Green)
- **BOTH_LEFT**: Cycle positions 1→2→3→1 (e.g., [A,B,C] → [B,C,A])
- **BOTH_RIGHT**: Cycle positions 4→5→6→4 (e.g., [X,Y,Z] → [Y,Z,X])
- **SPLIT**: Move left green card to position 4. Rotate last three cards (e.g., [X,Y,Z] → [Y,Z,X]). Fix front green card in position 3.