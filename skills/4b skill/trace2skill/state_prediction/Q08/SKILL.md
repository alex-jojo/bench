---
name: q08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Branch Determination**: Before each action, verify the positions of the two cards of the inspected color:
   - BOTH_LEFT if both are in positions 1-3
   - BOTH_RIGHT if both are in 4-6
   - SPLIT if one is in each half
2. **Color Isolation**: Actions must only affect the two cards of the inspected color. Do not alter other cards during rearrangement.
3. **Validation**: After applying an action, confirm the after-state matches expected rules (e.g., SPLIT swaps cards across halves, BOTH_LEFT swaps within the first half).

### Key-specific rules
- **K1 (G)**:
  - BOTH_LEFT: Swap G cards in positions 1-3
  - SPLIT: Move G cards to positions 1 and 4
  - BOTH_RIGHT: Swap G cards in positions 4-6
- **K2 (R)**:
  - BOTH_LEFT: Swap R cards in positions 1-3
  - SPLIT: Move R cards to positions 4 and 6
  - BOTH_RIGHT: Swap R cards in positions 4-6
- **K3 (B)**:
  - BOTH_LEFT: Swap B cards in positions 1-3
  - SPLIT: Move B cards to positions 1 and 4
  - BOTH_RIGHT: Swap B cards in positions 4-6

> Always verify that swapped cards match the inspected color (e.g., G cards remain G after swaps).

### BOTH_LEFT Enforcement
When branch is BOTH_LEFT:
1. Identify the two inspected color cards in positions 1-3
2. Swap them while keeping other cards untouched
3. Do NOT move non-inspected cards into the left half

**Key Check**: After swap, both inspected cards must remain in positions 1-3 with no other cards in that range

### Split position identification
For split cases, check if cards are in first (1-3) and second (4-6) halves. If one card is in first half and one in second, apply split rule. Swap cards so one moves to left half (positions 1-3) and one to right half (positions 4-6). Using BOTH_LEFT/BOTH_RIGHT for split cards is incorrect.

### Key Press Check
If the queue remains unchanged after pressing, avoid repeating the same key press.
