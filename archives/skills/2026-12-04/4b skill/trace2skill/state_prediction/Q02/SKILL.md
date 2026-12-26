---
name: q02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-Key Mapping
Use inspection_colors: K1→B, K2→G, K3→R. Always identify the two cards of the target color before pressing the key.

### Case Determination
When pressing a key:
- BOTH_LEFT: both cards in positions 1-3
- BOTH_RIGHT: both cards in positions 4-6
- SPLIT: one card in each half

### Rearrangement Rules
- BOTH_LEFT/BOTH_RIGHT: no action (pressing the key has no effect)
- SPLIT: swap the two cards between halves (position 3→4 or 4→5)

### Key-Specific Verification
- K1 (B): Swap B cards at positions 3 and 5 if split. Ensure both cards move consistently.
- K2 (G): Swap G cards at positions 3 and 5 if split. Confirm both cards are moved, not just one.
- K3 (R): Swap R cards at positions 4 and 5 if in right half. Ensure both cards are involved in the swap.

### Position Tracking Checklist
1. Before each press, list all card positions.
2. After each action, cross-check the after-state with the key's color and position rules.
3. If a transition contradicts expected rules, re-evaluate the key's action mechanics.

### Failure Patterns to Avoid
- Using SPLIT when cards are already split between halves
- Swapping both cards between halves when rule requires them to stay together
- Moving cards to second half when both are in first half (BOTH_LEFT violation)

### Recommended Key Order
Press K3 → K2 → K1 → K3 to align intermediate states with the target.

### Color-Specific Swapping Strategy
1. Identify the two cards of the target color.
2. Determine their positions (BOTH_LEFT, BOTH_RIGHT, SPLIT).
3. Swap them to align with the goal state, ensuring they remain in the same half if they are already in one.

### Position Alignment Check
After swapping, verify the target color cards are in the correct half (BOTH_LEFT/BOTH_RIGHT) or split positions as required by the goal state.

### Systematic Key Sequence
Press keys in sequence: K2 (G) → K3 (R) → K1 (B) to align with target color order. This ensures incremental progress toward the goal.
