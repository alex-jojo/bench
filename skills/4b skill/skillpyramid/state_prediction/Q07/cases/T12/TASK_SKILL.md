# Key-Color Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generalize color-based card rearrangement logic across key presses (K1, K2, K3) based on position relationships (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the key's color (B) and its position case (BOTH_RIGHT).
2. Locate the two cards of the key's color (B1 and B28) in positions 4 and 5 (right half).
3. Apply the rearrangement rule for BOTH_RIGHT: swap the other color's cards (R and G) to the left half.
4. Verify that the other color's cards are now in the left half.

## Retrieved Lessons
- **key-press-rearrangement**: Rearranges the other color's cards based on the key's color position.
- **state-prediction-q07-h17**: Identifies key press rules for K1 (B), K2 (R), and K3 (G) to rearrange other color cards based on key position.
- **key-color-position-rearrangement**: Uses position-based rearrangement rules to predict queue states.

## Execution Checklist
1. **Identify key's color and case**: K1 (B) with case BOTH_RIGHT.
2. **Locate key's color cards**: B1 (position 4), B28 (position 5).
3. **Determine other color cards**: R (positions 1, 2), G (positions 3, 6).
4. **Apply BOTH_RIGHT rule**: Swap G (position 6) to the left half.
5. **Swap G cards**: G68 (position 6) is swapped with G90 (position 3).
6. **Verify new queue**: R40, R36, G68, B1, B28, G90.

## Cautions
- Assumes the key press rule is consistent with the given case and color.
- Does not account for environmental feedback beyond the initial observation.
- If the other color's cards are already in the left half, no swap is needed.