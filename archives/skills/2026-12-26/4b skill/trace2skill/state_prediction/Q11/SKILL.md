---
name: q11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Mapping
Use K1 for red (R), K2 for green (G), and K3 for blue (B) based on the inspection_colors map.

### Branch Determination
- BOTH_LEFT: Both cards in positions 1-3
- BOTH_RIGHT: Both cards in positions 4-6
- SPLIT: Cards in different halves

### Action-Specific Effects
K1 (R): Swap cards in same half (BOTH_LEFT/BOTH_RIGHT) or move split cards to left.
K2 (G): Swap cards in same half or move split cards to middle.
K3 (B): Swap cards in same half or move split cards to right.

### Split Handling
When cards are split, swap positions 3/4 (split R) or 2/5 (split G) to align with target states.

### Verification
Before applying, confirm target color card positions. After action, ensure after-state matches recorded transitions. If unchanged, recheck color positions and rule application.

### Strategic Key Order
Press keys in sequence: K2 (G) → K3 (B) → K1 (R) to align colors systematically.

### Position Tracking
After each key press, verify both cards of the target color are in the correct half as per the rearrangement rule.

### Order Preservation
Maintain original order of non-target cards during transitions. Only rearrange the two target color cards according to the specified rule.
