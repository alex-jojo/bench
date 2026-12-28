# Predict Queue After K2 Split Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with a SPLIT case, focusing on rearranging red cards based on their positions.

## Possible Strategies
Identify the two red cards in the current queue, determine their positions relative to the SPLIT case, and apply the rearrangement rule for K2 (R) in split case.

## Retrieved Lessons
- **color-position-queue-rearrangement**: Identifies color-based rearrangement rules.
- **key-press-queue-rearrangement-color-position**: Applies color-position logic to key presses.
- **state-prediction-q08-h15**: Maps key-color to case-specific rules for K2 (R) in SPLIT case.
- **state-prediction-q08-h20**: Provides specific rules for K2 (R) in SPLIT case, including swapping left R to right half and right R to end.

## Execution Checklist
1. **Locate Red Cards**: Identify the two red cards in the current queue.
   - Current queue: G5, R62, G85, R65, B31, B93.
   - Red cards are at positions 2 (R62) and 4 (R65).

2. **Verify SPLIT Case**: Confirm one red card is in the first half (positions 1-3), and one in the second half (positions 4-6).
   - R62 is in position 2 (left half), R65 is in position 4 (right half).

3. **Apply K2 Split Rule**: Swap the left red card (position 2) with the card in position 4 (R65), and move the right red card (originally at position 4) to the end (position 6).
   - After swapping, red cards are at positions 4 (R62) and 2 (R65).
   - Move the right red card (R65) to position 6.

4. **Generate New Queue**: Rearrange the queue according to the rule.
   - New queue: G5, G85, G85, R62, B31, R65.

## Cautions
- Assumes the split case is valid (one red in each half). If cards are not split, this skill would fail.
- Requires accurate initial queue parsing.
- The final queue must maintain two of each color (R, B, G).