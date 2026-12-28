

### Color-Based Rearrangement Rules

**Condition**: Find both cards of the color assigned to the chosen key.

**Decision**: 
- BOTH_LEFT: Swap with rightmost (5-6)
- BOTH_RIGHT: Swap with leftmost (1-2)
- SPLIT: Apply SPLIT

**Effect**: Rearrange cards according to the selected rule, maintaining the same six card IDs in the queue.

### Rule: K1_B_rearrangement
If both B cards are in positions 1-3, swap them with the two rightmost cards (positions 5-6). If both in 4-6, swap them with the two leftmost cards (positions 1-2). If split, apply SPLIT.

### Rule: K2_R_rearrangement
If both R cards are in positions 1-3, swap them with the two rightmost cards (positions 5-6). If both in 4-6, swap them with the two leftmost cards (positions 1-2). If split, apply SPLIT.

### Rule: K3_G_rearrangement
If both G cards are in positions 1-3, swap them with the two rightmost cards (positions 5-6). If both in 4-6, swap them with the two leftmost cards (positions 1-2). If split, apply SPLIT.
