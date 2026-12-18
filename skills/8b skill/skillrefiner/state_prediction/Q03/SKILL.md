---
name: q03-next-state
description: Predict the complete state after one action.
---
# Transition rules

## K1 (G) rules
- **BOTH_LEFT**: Move both G cards right by one position (e.g., positions 1-2 → 2-3, 1-3 → 2-4). Confirmed in Q03/H07.
- **BOTH_RIGHT**: Move both G cards left by one position (e.g., positions 5-6 → 4-5). Confirmed in Q03/H07.
- **SPLIT**: Move left G card to position 1 (e.g., positions 1-6 → 1-6, positions 3-6 → 1-6). Confirmed in Q03/H08, Q03/H16. Note: Conflicts in Q03/H01 (right G moves left) and Q03/H04 (left G moves to 3) are unresolved.

## K2 (R) rules
- **BOTH_LEFT**: Move both R cards right by one position (e.g., positions 1-2 → 2-3, 1-3 → 2-4). Confirmed in Q03/H07. Note: Q03/H01 shows swaps with blue, but this is inconsistent with general rules.
- **BOTH_RIGHT**: Move left R card to position 1, right R card to position 5 (e.g., positions 5-6 → 1-5). Confirmed in Q03/H07, Q03/H15. Note: Q03/H15 shows left R moving to 2, but this is an exception.
- **SPLIT**: Move left R card to position 1 (e.g., positions 1-5 → 1-5). Confirmed in Q03/H04, Q03/H08. Note: Q03/H12 shows conflicting movement patterns.

## K3 (B) rules
- **BOTH_LEFT**: Move right B card to position 5 (e.g., positions 1-2 → 1-5). Confirmed in Q03/H06. Note: Q03/H01 shows swaps with green, but this is inconsistent.
- **BOTH_RIGHT**: Leave queue unchanged (e.g., positions 5-6 → 5-6). Confirmed in Q03/H06. Note: Q03/H14 shows swaps with green, but this is an exception.
- **SPLIT**: Move left B card to left half (positions 1-2), right B card to right half (positions 5-6). Confirmed in Q03/H04, Q03/H06, Q03/H15. Note: Positional shifts vary (e.g., Q03/H04: left B → 2, Q03/H15: left B → 1).

## Unresolved cases
- K1 (G) SPLIT: Conflicts in Q03/H01 (right G moves left) and Q03/H04 (left G → 3).
- K2 (R) BOTH_LEFT: Conflicts in Q03/H01 (swaps with blue) vs. Q03/H07 (shifts right).
- K3 (B) BOTH_RIGHT: Conflicts in Q03/H14 (swaps with green) vs. Q03/H06 (no change).

