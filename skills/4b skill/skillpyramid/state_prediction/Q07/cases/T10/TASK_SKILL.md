# Key-Color Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generalize color-based card rearrangement logic across key presses (K1, K2, K3) based on position relationships (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the key's color (B) and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT) of the key's color cards.
3. Rearrange the other color's (G) cards to the right half based on the key's position.

## Retrieved Lessons
- **key-press-rearrangement**: Rearranges the other color's cards based on the key's color position.
- **state-prediction-q07-h17**: Identifies key press rules for B, R, G to rearrange other color cards.

## Execution Checklist
1. **Identify key's color**: K1 inspects B.
2. **Locate B cards**: Positions 2 and 3 (B49, B35).
3. **Determine case**: BOTH_LEFT (B cards in positions 1-3).
4. **Identify other color**: G (cards at positions 1 and 4).
5. **Apply rearrangement rule**: Swap G cards to the right half (positions 4-6).
   - Move G49 (position 1) to position 4.
   - Move G9 (position 4) to position 5.
6. **Form new queue**: [B49, B35, R44, G49, G9, R39].

## Cautions
- Ensure the key's color and case are correctly identified.
- Verify that the other color's cards are swapped according to the key's position.
- Ambiguity in determining the "other color" may require clarification.