# Key-Color Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generalize color-based card rearrangement logic across key presses (K1, K2, K3) based on position relationships (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the key's color and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. Apply the key-press-rearrangement skill to swap the other color's cards based on the key's position.

## Retrieved Lessons
- **key-press-rearrangement**: Rearranges the other color's cards based on the key's color position.
- **state-prediction-q07-h17**: Uses key position rules to determine rearrangement for K1, K2, K3.
- **key-color-position-rearrangement**: Determines case (BOTH_LEFT, BOTH_RIGHT, SPLIT) for key color cards.

## Execution Checklist
1. **Identify key color**: K3 corresponds to color G.
2. **Locate G cards**: G30 (position 1), G5 (position 3) → BOTH_LEFT case.
3. **Determine other color**: The other color is R (since K3 is G, and the other color is R).
4. **Apply rearrangement**: For BOTH_LEFT, swap R's cards to the right half.
   - Current R positions: R31 (position 2), R59 (position 6).
   - Swap R31 (position 2) with B44 (position 4).
5. **Form new queue**: 
   - Positions 1-3: G30, B44, G5
   - Positions 4-6: R31, B64, R59

## Cautions
- Assumes consistent rule tables; may need adjustment for split cases or color overlaps.
- Verify that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.