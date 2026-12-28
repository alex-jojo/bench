# Key-Press Rearrangement for K2 (R) with SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generalize color-based card rearrangement logic across key presses (K1, K2, K3) based on position relationships (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the key's color (R) and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. Apply the SPLIT rule to rearrange the other color's (B and G) cards to adjacent positions in the right half.

## Retrieved Lessons
- **key-press-rearrangement**: Rearranges the other color's cards based on the key's color position.
- **state-prediction-q07-h17**: Applies key press rules for K2 (R) based on card positions.
- **key-color-position-rearrangement**: Uses case-based swapping (SPLIT) for key color position.

## Execution Checklist
1. **Identify R cards**: Locate R83 (position 3) and R15 (position 5). They are in SPLIT case (one in left, one in right).
2. **Check other colors**: B cards are in positions 1 and 2 (left), G cards are in positions 4 and 6 (positions 4 is left, 6 is right).
3. **Apply SPLIT rule**: Swap other color (B and G) cards to adjacent positions in the right half.
   - Move B cards (positions 1 and 2) to positions 5 and 6.
   - Move G cards (positions 4 and 6) to positions 4 and 5.
4. **Generate new queue**:
   - Position 1: G36 (original position 4)
   - Position 2: G38 (original position 6)
   - Position 3: R83 (unchanged)
   - Position 4: B90 (original position 1)
   - Position 5: B77 (original position 2)
   - Position 6: R15 (original position 5)

## Cautions
- Ensure R cards are in SPLIT case before applying rule.
- Verify queue IDs remain unchanged (no card IDs are altered).
- Double-check that other color cards are correctly swapped to the right half.