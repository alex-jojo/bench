---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (R)
- **BOTH_LEFT**: Swap left R cards (positions 1-3) if both present.
- **BOTH_RIGHT**: Swap right R cards (positions 4-6) if both present.
- **SPLIT**: Swap R cards (one in each half) if split. **Note**: Conflicting trace Q01/H05 shows movement instead of swap, indicating unresolved conditions.

### K2 (B)
- **BOTH_LEFT**: Move right B to end (position 6) if both in left half.
- **BOTH_RIGHT**: Leave queue unchanged if both in right half. **Note**: Conflicting trace Q01/H02 shows movement instead of no action.
- **SPLIT**: Swap B cards (positions 2-6) if split. **Note**: Conflicting trace Q01/H02 shows movement instead of swap.

### K3 (G)
- **BOTH_LEFT**: Move right G to end (position 6) if both in left half.
- **BOTH_RIGHT**: Swap G cards (positions 4-6) if both in right half.
- **SPLIT**: Swap G cards (positions 2-6) if split. **Note**: Conflicting trace Q01/H09 shows movement instead of swap.

## Key observations
- **Q01/H05**: K1 (R) SPLIT action contradicts cluster rule (swap vs. move).
- **Q01/H02**: K2 (B) SPLIT action contradicts cluster rule (move vs. swap).
- **Q01/H09**: K3 (G) SPLIT action contradicts cluster rule (move vs. swap).
- **Q01/H16**: K1 (R) BOTH_LEFT action contradicts cluster rule (swap vs. no change).

## Unresolved cases
- K1 (R) SPLIT: Action depends on card positions despite branch definition.
- K2 (B) SPLIT: Action varies between swap, move, and no change.
- K3 (G) SPLIT: Action varies between swap and move.
