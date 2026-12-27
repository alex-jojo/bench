---
name: q09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Branch Determination
- **BOTH_LEFT**: Both cards of the inspected color in positions 1-3
- **BOTH_RIGHT**: Both cards in positions 4-6
- **SPLIT**: One card in each half (1-3 vs 4-6)

### Color-based Rearrangement
1. Find both cards of the inspected color
2. Apply rules based on their positions:
   - BOTH_LEFT: Keep both in positions 1-3
   - BOTH_RIGHT: Keep both in positions 4-6
   - SPLIT: Swap cards between halves (e.g., position 3 ↔ 4, 2 ↔ 5)

### Key-specific Rules
- **K1 (R)**: When BOTH_LEFT, swap R cards in 1-3; when SPLIT, swap R cards between halves.
- **K2 (B)**: When BOTH_LEFT, swap B cards in 1-3; when SPLIT, swap B cards between halves.
- **K3 (G)**: When BOTH_LEFT, swap G cards in 1-3; when BOTH_RIGHT, swap G cards in 4-6.

### Validation Checks
1. Confirm card positions match branch requirements before action
2. Only swap the two color cards; other cards remain unchanged
3. Verify queue length remains 6 and no card moves outside its allowed half

### SPLIT Case Example
Example: K1 (R) with SPLIT swaps R22 (pos4) and R63 (pos6) to achieve goal state.

### Consistency Rule
The same key-case combination must use the same rearrangement rule throughout the task.

### Failure Handling
- If validation fails, re-evaluate branch determination
- If cards move outside allowed halves, retry with corrected positions

### Verification Checklist
1. Confirm the exact positions of the target color's cards before applying a rule
2. Ensure the same rule is applied consistently for the same key and branch
3. Only swap/move cards of the inspected color; no cross-color manipulation
