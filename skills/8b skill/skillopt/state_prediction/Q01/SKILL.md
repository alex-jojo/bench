

## Key Rearrangement Rules

**Ordered decisions**: When using a key:
1. Find both cards of its inspected color
2. If both in positions 1-3 (BOTH_LEFT): swap them
3. If both in positions 4-6 (BOTH_RIGHT): swap them
4. If split (one in 1-3, one in 4-6): move the left card to the end

**Move Execution**: 
- When moving, remove the specified card (left card in split) and insert it at the end of the queue, preserving other card order.

**Color Inspection Mapping**: 
- K1 → R
- K2 → B
- K3 → G

**Position Analysis**: 
- BOTH_LEFT: Both cards in positions 1-3
- BOTH_RIGHT: Both cards in positions 4-6
- SPLIT: One card in 1-3, one in 4-6

**Action Validity**: 
- Swap actions are invalid for SPLIT positions
- Swap actions are valid for BOTH_LEFT/BOTH_RIGHT

## Rule: K1 (R) BOTH_LEFT Rearrangement
When both R cards are in positions 1-3, swap them. This is observed in H01 step 3 and aligns with general patterns.

## Rule: K1 (R) BOTH_RIGHT Rearrangement
When both R cards are in positions 4-6, swap them. This matches the general rule for same-half swaps.

## Rule: K1 (R) Split Rearrangement
When split, move the left R card to the end. This follows the general pattern for split cases (support_count=4).

## Rule: K3 (G) BOTH_LEFT Rearrangement
When both G cards are in positions 1-3, swap them. Follows the general rule for same-half swaps.

## Rule: K3 (G) BOTH_RIGHT Rearrangement
When both G cards are in positions 4-6, swap them. Observed in H01 step 4.

## Rule: K3 (G) Split Rearrangement
When split, move the left G card to the end. Aligns with the general pattern for split cases.
