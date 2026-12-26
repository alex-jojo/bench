---
name: q09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Mapping
- K1 → R, K2 → B, K3 → G. Always use the key matching the inspected color.

### Branch Determination
- BOTH_LEFT: Both cards in positions 1-3.
- BOTH_RIGHT: Both cards in positions 4-6.
- SPLIT: One card in each half.

### Color-Specific Movement Rules
- **BOTH_LEFT/BOTH_RIGHT**: Swap cards to target half (e.g., move R cards from 4-6 to 1-3).
- **SPLIT**: Swap split cards to align left card in target half.

### Key Order Strategy
Use K2 → K1 → K3 sequence to systematically address color-based rearrangement.

### Verification Checklist
1. Confirm key-color mapping via inspection_colors.
2. Locate both cards of the key's color.
3. Determine branch type (BOTH_LEFT/BOTH_RIGHT/SPLIT).
4. Apply rearrangement rule strictly (swap both in same-half cases, swap split cards).
5. Verify state differs from before (even if unchanged, action costs 1).
