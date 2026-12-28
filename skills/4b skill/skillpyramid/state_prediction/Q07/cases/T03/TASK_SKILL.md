# Key-Press-Rearrangement for K2 (R) with SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K2 with color R and case SPLIT, rearranging the two R cards to be in the same half.

## Possible Strategies
1. Identify the two cards of the color assigned to K2 (R).
2. Determine their positions in the current queue.
3. Apply the SPLIT case rule to rearrange them so they are in the same half.
4. Generate the new queue state based on the rearrangement.

## Retrieved Lessons
- **key-press-rearrangement**: Rearranges the two cards of the other color based on the key's color position (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q07-h17**: Identifies key press rules for K1 (B), K2 (R), and K3 (G) to rearrange other color cards based on key position.

## Execution Checklist
1. **Identify R cards**: Find both R cards in the current queue.
   - Current queue: R88 (1), B15 (2), G93 (3), B23 (4), R12 (5), G8 (6).
   - R cards at positions 1 and 5.

2. **Determine case**: Check if the R cards are in different halves (SPLIT).
   - Position 1 (first half), position 5 (second half) → SPLIT.

3. **Apply SPLIT rule**: Rearrange the R cards to be in the same half.
   - Move R12 (position 5) to position 2 (first half).
   - Resulting positions: R88 (1), R12 (2), G93 (3), B23 (4), B15 (5), G8 (6).

4. **Generate new queue**: Ensure the rearrangement results in both R cards in the first half.

## Cautions
- The same key and case (SPLIT) always use the same rearrangement rule.
- The action costs one action even if the queue remains unchanged.
- Current observations and environment feedback always override this skill.