

## Rule: Rearrangement by Color Position

If the two cards of the chosen key's color are:
- Both in positions 1-3 → apply BOTH_LEFT
- Both in positions 4-6 → apply BOTH_RIGHT
- One in 1-3 and one in 4-6 → apply SPLIT

BOTH_LEFT: Swap cards to first half (positions 1-3)
BOTH_RIGHT: Swap cards to second half (positions 4-6)
SPLIT: Swap cards between halves (positions 1-3 and 4-6)

This rule ensures cards are moved to correct halves based on their initial positions.

### Key-Specific Rearrangement Rules

**K1 (B):**
- BOTH_LEFT: Move cards to positions 1 and 2
- BOTH_RIGHT: Move cards to positions 4 and 5
- SPLIT: Move cards to positions 3 and 4

**K2 (G):**
- BOTH_LEFT: Move cards to positions 1 and 6
- BOTH_RIGHT: Move cards to positions 4 and 5
- SPLIT: Move cards to positions 5 and 6

**K3 (R):**
- BOTH_LEFT: Move cards to positions 1 and 2
- BOTH_RIGHT: Move cards to positions 4 and 5
- SPLIT: Move cards to positions 1 and 6

### State Transition Rules

**For K1 (B):**
- If both cards are in positions 1-3 → swap to 1 and 2
- If both cards are in positions 4-6 → swap to 4 and 5
- If cards are split → swap to 3 and 4

**For K2 (G):**
- If both cards are in positions 1-3 → swap to 1 and 6
- If both cards are in positions 4-6 → swap to 4 and 5
- If cards are split → swap to 5 and 6

**For K3 (R):**
- If both cards are in positions 1-3 → swap to 1 and 2
- If both cards are in positions 4-6 → swap to 4 and 5
- If cards are split → swap to 1 and 6

For key K1 (B), K2 (G), K3 (R): when both cards are in the same half, swap their positions. This leads to the target queue in all successful trajectories.
