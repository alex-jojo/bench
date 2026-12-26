---
name: q07-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Key-specific rules
**K1 (B) SPLIT**: Rotate positions 3-4-5-6 clockwise (supported by H02 steps 4, H04 steps 2/4/5, H05 step 2).
**K2 (R) BOTH_RIGHT**: Rotate positions 2-3-4-5-6 clockwise (supported by H04 step 1, H05 step 3).
**K3 (G) SPLIT**: Swap positions 3 and 6 (supported by H02 steps 2/6, H04 step 3, H09 step 1).

**K3 (G) BOTH_LEFT**: Move both greens to front, shifting others right (H05 step 1, H08 step 1).
**K3 (G) BOTH_RIGHT**: Rotate positions 4-6 left (H03 step 3, H13 step 1).

**K1 (B) BOTH_LEFT**: Move blues to positions 2 and 4 (H12 step 1, H16 step 2).
**K2 (R) BOTH_LEFT**: Swap positions 1 and 5 (H19 step 4, H14 step 1).

### Unresolved cases
- **K1 (B) BOTH_RIGHT**: No observed behavior.
- **K2 (R) SPLIT**: Conflicting patterns (H12 steps 3-5, H07 steps 2-5).
- **K3 (G) BOTH_LEFT/BOTH_RIGHT**: Partially supported but need more testing (H20 steps 1-3, H19 step 5).

### Simultaneous changes
When an action is taken, only the positions specified by the rule are altered. Other cards remain in their original positions. For example, K2 (R) BOTH_RIGHT affects positions 2-6, but cards in position 1 are unchanged.

### No-ops
If the action leaves the queue unchanged (e.g., no cards of the target color), the action still counts as one step but has no effect on the queue.
