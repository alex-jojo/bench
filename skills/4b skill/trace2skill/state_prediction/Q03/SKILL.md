---
name: q03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Verify color positions**: Before applying any rule, explicitly check the positions of the two cards for the inspected color (use inspection_colors[K]).
2. **Determine branch**: Based on their positions, apply BOTH_LEFT (both in 1-3), BOTH_RIGHT (both in 4-6), or SPLIT (one in each half).
3. **Enforce target-only swaps**: Only rearrange the two inspected color cards; other cards remain in original positions.
4. **Validate after-state**: Confirm resulting state matches recorded before/after states for the chosen key and branch.

### Branch Determination
- BOTH_LEFT: Both cards in positions 1-3
- BOTH_RIGHT: Both cards in positions 4-6
- SPLIT: One card in each half

### Color Verification
- Use inspection_colors[K] to confirm the color for the chosen key (e.g., K1=G, K2=R, K3=B)
- Locate both cards of the key's color in the current state

### Specific Transitions
For K1 (G):
- BOTH_LEFT: Swap green cards in positions 1-3
- BOTH_RIGHT: Swap green cards in positions 4-6
- SPLIT: Swap green card in position 3 with one in positions 4-6

For K2 (R):
- BOTH_LEFT: Swap red cards in positions 1-3
- BOTH_RIGHT: Swap red cards in positions 4-6
- SPLIT: Swap red card in position 3 with one in positions 4-6

For K3 (B):
- BOTH_LEFT: Swap blue cards in positions 1-3
- BOTH_RIGHT: Swap blue cards in positions 4-6
- SPLIT: Swap blue card in position 3 with one in positions 4-6

### Common mistakes to avoid
- Do not swap non-inspected color cards during rearrangement.
- Always confirm the inspected color's card positions before applying any rule.
- If after-state contains unrelated card movements, re-evaluate the rule application.
