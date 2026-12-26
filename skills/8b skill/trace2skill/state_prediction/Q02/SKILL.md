# Complete skill directory

## File SKILL.md

---
name: q02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-Card Validation
Before executing any action:
1. Confirm the inspected color's card positions match the current configuration (BOTH_LEFT/BOTH_RIGHT/SPLIT)
2. Verify all swaps involve only cards of the inspected color
3. Check if the swap directly advances toward the goal state

### Specific Rearrangement Rules
- **BOTH_LEFT**: Swap target cards within left half (1-3)
- **BOTH_RIGHT**: Swap target cards within right half (4-6)
- **SPLIT**: Move left-half card to right half and right-half card to left half, preserving relative order

### Key-Specific Rules
- **K1 (B)**: Prioritize grouping B cards in same half. In SPLIT, move right card to left half first (e.g., 4→2). In BOTH_RIGHT, shift leftward (4→3, 6→5). Always verify B card order.
- **K2 (G)**: In SPLIT, move right card to left half first (e.g., 5→1). In BOTH_RIGHT, move left card to left half (5→1). In BOTH_LEFT, move second G to position 6.
- **K3 (R)**: In SPLIT, move right card to left half first (e.g., 6→3). In BOTH_RIGHT, shift leftward (5→4, 6→5). Verify R card positions after every action.

### Verification Procedures
- After each action, compare state to goal. If no progress, revert and re-evaluate.
- Ensure non-target cards follow original order relative to displaced cards.
- The same key-case pair must use consistent displacement patterns.

See [references/transition-rules.md](references/transition-rules.md) for detailed success examples.


## File references/transition-rules.md

## Success Transition Examples
### K2 in SPLIT Case
Before: [G56, R37, R15, G97, B63, R15] → After: [G56, R37, B17, G97, B63, R15]
### K1 in BOTH_RIGHT Case
Before: [G97, G56, R37, B17, B63, R15] → After: [G97, G56, B17, B63, R15, R37]
### K3 in BOTH_RIGHT Case
Before: [G97, G56, B17, B63, R15, R37] → After: [B63, G56, B17, G97, R15, R37]

