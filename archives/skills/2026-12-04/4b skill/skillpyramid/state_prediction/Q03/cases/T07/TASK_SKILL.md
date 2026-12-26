# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G and case BOTH_RIGHT, based on color-specific rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Verify their positions match the BOTH_RIGHT case (both in positions 4-6).
3. Apply the color-specific rearrangement rule for K1 with BOTH_RIGHT case.
4. Predict the resulting queue after the press.

## Retrieved Lessons
- **color-based-card-rearrangement**: For BOTH_RIGHT case, swap the two cards of the key's color with the cards in the left half (positions 1-3).
- **state-prediction-q03-h03**: For K1 (G) and BOTH_RIGHT, swap the G cards with the cards in the left half (positions 1-3).

## Execution Checklist
1. **Identify G cards**: Locate both G cards in the current queue.
   - Current queue: R28 B26 R59 G12 G93 B47
   - G cards are at positions 4 (G12) and 5 (G93).

2. **Verify case**: Check if both G cards are in positions 4-6.
   - Yes, both are in positions 4 and 5.

3. **Apply rearrangement rule**: Swap the G cards with the cards in the left half (positions 1-3).
   - Left half cards: R28 (1), B26 (2), R59 (3).
   - Swap G12 (4) and G93 (5) with R28 (1) and B26 (2).

4. **Predict queue**: After swapping, the new queue is:
   - Positions 1-3: G12, G93, R59
   - Positions 4-6: R28, B26, B47

## Cautions
- Ensure the case consistency (BOTH_RIGHT) and color inspection matches (G).
- Account for action cost even if the queue remains unchanged.
- Verify that the terminal reward (1) is achieved if the queue matches the goal state.