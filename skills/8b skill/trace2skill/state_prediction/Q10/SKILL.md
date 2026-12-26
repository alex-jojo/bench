---
name: q10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Position Verification
1. **Confirm inspected color positions**: Before applying any rule, explicitly verify the exact positions of both cards of the inspected color (e.g., blue for K2) in the current queue.
2. **Case classification**: Use BOTH_LEFT (positions 1-3), BOTH_RIGHT (positions 4-6), or SPLIT (one in each half) based on this verification.

### Split Case Priority
When a split occurs (one card in each half), **always move only the left card to the right half** to preserve the right card's position for future steps. This prevents critical cards like B28 from being displaced prematurely.

### Key-Specific Manipulation
For G cards (K1), **use K1 exclusively** when their positions are critical to the goal. This ensures alignment with target configurations like G74 in position 2 and G32 in position 5.

### Consistent Rearrangement
For each key-case combination:
- **K1 (G)**: BOTH_LEFT → move left G to front (position 1); SPLIT → move left G to right half (positions 4-6); BOTH_RIGHT → move left G to position 4
- **K2 (B)**: BOTH_LEFT → move left B to front (position 1); SPLIT → move left B to right half (positions 4-6); BOTH_RIGHT → move left B to position 4
- **K3 (R)**: BOTH_LEFT → move left R to front (position 1); SPLIT → move left R to right half (positions 4-6); BOTH_RIGHT → move left R to position 4

### Verified Examples
- **K1 (G) Split**: [G88, B47, B40, G7, R40, R41] → [B40, B47, G88, G7, R40, R41]
- **K3 (R) Both Right**: [B40, B47, G88, G7, R40, R41] → [B40, R41, G88, G7, R40, B47]
- **K2 (B) Split**: [B40, R41, G88, G7, R40, B47] → [B40, G88, G7, R40, B47, R41]

### Checklist
- Verify color positions before applying action
- Use key-specific rules for rearrangement
- Prioritize moving left card in split cases
- Avoid fixed swaps; adapt positions based on target half
- Monitor K3 (R) for patterns due to incomplete success records
- Evaluate impact on critical cards like G92, B28, and G74
