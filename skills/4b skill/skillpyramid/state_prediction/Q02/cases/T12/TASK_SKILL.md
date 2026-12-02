# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color G) with the case BOTH_RIGHT, based on color position rules.

## Possible Strategies
1. Identify the two G cards in the queue.
2. Confirm they are in positions 4–6 (BOTH_RIGHT case).
3. Swap their positions within the right half.
4. Output the new queue state.

## Retrieved Lessons
- **key-color-position-based-rearrangement**: Rearrange two cards of the inspected color based on their positions (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q02-h03**: For K2 (G) in BOTH_RIGHT, swap the two G cards within the right half.

## Execution Checklist
1. **Locate G cards**: Identify the two G cards in the current queue.
   - Current queue: B94, B85, R41, R78, G14, G62.
   - G cards are at positions 5 (G14) and 6 (G62).

2. **Confirm case**: Verify both G cards are in positions 4–6 (BOTH_RIGHT).
   - Positions 5 and 6 are within the right half.

3. **Apply rearrangement rule**: Swap the two G cards within the right half.
   - Swap G14 (position 5) and G62 (position 6).

4. **Output new queue**: After swapping, the queue becomes:
   - B94, B85, R41, R78, G62, G14.

## Cautions
- Ensure the G cards are indeed in the right half before applying the rule.
- The action costs one action even if the queue remains unchanged (though in this case, the queue changes due to the swap).
- Always verify the final queue matches the expected rearrangement after the key press.