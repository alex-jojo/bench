# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (Green) when both Green cards are in the right half (positions 4-6).

## Possible Strategies
1. Confirm K2's assigned color (Green) and position case (BOTH_RIGHT).
2. Identify the current positions of both Green cards in the queue.
3. Apply the color-position swap rule for BOTH_RIGHT case (move both cards to left half, maintaining order).
4. Predict the resulting queue configuration.

## Retrieved Lessons
- **Color-Position Swap Rule**: For BOTH_RIGHT case, move both cards to the left half (positions 1-3) while maintaining their original order.
- **Key-Color Mapping**: K2 is associated with Green (G), and the current queue has both G cards in positions 5 and 6.
- **Queue Structure**: The queue maintains six distinct cards, and rearrangement follows strict positional rules.

## Execution Checklist
1. **Verify Key-Color Mapping**: Confirm K2 corresponds to Green (G) via inspection_colors.
2. **Identify Card Positions**: Check the current queue to locate both G cards (positions 5 and 6).
3. **Apply Rearrangement Rule**: Move both G cards to the left half (positions 1 and 2) while maintaining their original order (G36 → position 1, G54 → position 2).
4. **Adjust Remaining Cards**: Shift the original left half cards (positions 1-3: B82, R68, B29) to the right half (positions 4-6), preserving their order.

## Cautions
- Assumes consistent application of the BOTH_RIGHT rearrangement rule for K2.
- No overlapping moves or simultaneous key presses are considered.
- The queue must retain six distinct cards with no duplicates.