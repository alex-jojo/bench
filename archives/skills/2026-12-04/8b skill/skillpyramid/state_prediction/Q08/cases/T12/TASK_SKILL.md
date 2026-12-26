# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color G) with a split position case, applying the specific rearrangement rule for K1/G.

## Possible Strategies
1. Confirm the position case for color G is SPLIT.
2. Execute the rearrangement rule for K1/G in a SPLIT case.
3. Predict the resulting queue configuration.

## Retrieved Lessons
- **detect-position-case-and-move**: Identify the position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the target color.
- **state-prediction-q08-h11**: For K1/G in SPLIT case, swap the rightmost card (position 4) with the leftmost card (position 1).
- **state-prediction-q08-h17**: Apply key-specific movement rules based on position case.

## Execution Checklist
- **Confirm Position Case**: Verify that color G cards are in positions 3 (left half) and 5 (right half), confirming SPLIT case.
- **Apply Movement Rule**: Swap the card at position 4 (R40) with the card at position 1 (B21).
- **Predict Result**: The new queue will be [R40, B57, G95, B21, G67, R69].

## Cautions
- Assumes the split case rule for K1/G is to swap positions 1 and 4.
- Verify the movement aligns with the detected position case.
Current observations and environment feedback always override this skill.