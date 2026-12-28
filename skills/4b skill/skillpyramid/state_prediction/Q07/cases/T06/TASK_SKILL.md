# Key-Color Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generalize color-based card rearrangement logic across key presses (K1, K2, K3) based on position relationships (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the key's color (R for K2) and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. Apply the corresponding rearrangement rule to the other color's cards (B or G).
4. Generate the new queue state.

## Retrieved Lessons
- **key-press-rearrangement**: Rearranges the other color's cards based on the key's color position.
- **state-prediction-q07-h17**: Identifies key press rules for K1, K2, and K3 based on card positions.
- **key-color-position-rearrangement**: High-level pattern for rearrangement based on key-color position.

## Execution Checklist
1. **Identify key's color**: K2 corresponds to color R.
2. **Locate R cards**: Positions 1 (R43) and 2 (R85) → BOTH_LEFT case.
3. **Determine other color**: The other color is B (since G is in positions 4 and 6, but B is in 3 and 5).
4. **Apply rearrangement rule**: For BOTH_LEFT, swap the other color's cards (B) to the right half.
5. **Swap B cards**: Move B70 (position 3) to position 4 and B10 (position 5) to position 6.
6. **Generate new queue**: R43, R85, G69, B70, G31, B10.

## Cautions
- Ensure the key's color (R) is correctly identified.
- Verify that the other color's cards (B) are swapped to the right half.
- The same key and case always use the same rearrangement rule.
- Current observations and environment feedback always override this skill.