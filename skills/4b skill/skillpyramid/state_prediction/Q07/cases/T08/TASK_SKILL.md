# Key-Press-Rearrangement for K3 (G) with BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K3 with inspection color G and case BOTH_RIGHT, based on the key's color position and rearrangement rules.

## Possible Strategies
1. Identify the two cards of the key's color (G) in the current queue.
2. Determine the case (BOTH_RIGHT) and apply the corresponding rearrangement rule.
3. Rearrange the other color's cards (B and R) based on the key's position.

## Retrieved Lessons
- **key-press-rearrangement**: Rearranges the two cards of the other color based on the key's color position.
- **state-prediction-q07-h17**: Applies key press rules for K3 (G) based on card positions.
- **key-color-position-rearrangement**: Uses BOTH_LEFT, BOTH_RIGHT, or SPLIT based on the key's color position.

## Execution Checklist
- **Identify key's color (G)**: Check positions 4 and 6 for G cards (G85 and G19).
- **Confirm case (BOTH_RIGHT)**: Both G cards are in positions 4-6.
- **Rearrange other colors (B and R)**: Move B and R cards to the right half based on the key's position.
- **Swap B cards**: Move B97 (position 2) to position 5 and B98 (position 5) to position 6.
- **Swap R cards**: Move R41 (position 1) to position 4 and R29 (position 3) to position 5.

## Cautions
- Ensure the key's color is correctly identified and the case is accurately determined.
- The same rearrangement rule applies for the same key and case.
- The queue must retain the same six card IDs, only their positions change.
- Current observations and environment feedback always override this skill.