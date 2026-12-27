---
name: q05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-specific rearrangement rules

- **K1 (B)**:
  - **BOTH_LEFT**: Move right B card to right half (positions 4-6)
  - **SPLIT**: Swap B cards across the middle (positions 3 and 4)
  - **BOTH_RIGHT**: Do nothing

- **K2 (R)**:
  - **BOTH_LEFT**: Move right R card to right half (positions 4-6)
  - **SPLIT**: Swap R cards across the middle (positions 3 and 4)
  - **BOTH_RIGHT**: Do nothing

- **K3 (G)**:
  - **BOTH_LEFT**: Move right G card to right half (positions 4-6)
  - **SPLIT**: Swap G cards across the middle (positions 3 and 4)
  - **BOTH_RIGHT**: Do nothing

### Color Position Analysis
1. For the inspected color, identify both cards and their positions.
2. Apply rule:BOTH_LEFT if both in positions 1-3; rule:BOTH_RIGHT if both in 4-6; rule:SPLIT if split.
3. Verify the after-state adheres to the rule's position constraints.

### Rule Enforcement
- ALWAYS check initial positions before applying any action.
- If a rule's position constraints are violated in the after-state, the transition is invalid.

### Branch Determination
1. For **BOTH_LEFT**: Both cards in positions 1-3. Do not move them.
2. For **BOTH_RIGHT**: Both cards in positions 4-6. Do not move them.
3. For **SPLIT**: One card in 1-3, one in 4-6. Swap them to opposite halves.

### Key-Color Enforcement
Always apply the action to the inspected color's cards only. Verify the color before rearranging.
