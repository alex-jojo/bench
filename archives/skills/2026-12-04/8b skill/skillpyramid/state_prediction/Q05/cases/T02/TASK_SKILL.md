# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color R) with a BOTH_RIGHT position case, applying standardized rearrangement rules.

## Possible Strategies
1. Confirm K2's inspection color (R) and verify the position case (BOTH_RIGHT) for R cards.
2. Apply the rearrangement rule for BOTH_RIGHT: swap the positions of the two R cards within the right half (positions 4-6).
3. Predict the resulting queue configuration after the swap.

## Retrieved Lessons
- **color-position-rearrangement**: Both cards in the same half (BOTH_LEFT/BOTH_RIGHT) are moved to the opposite half. Split cards are swapped between halves.
- **state-prediction-q05-h06**: For K2 (R), pressing when both cards are in the right half swaps their positions within the right half.
- **state-prediction-q05-h10**: Key presses affect card positions based on color and positional state, with specific rules for R in BOTH_RIGHT.

## Execution Checklist
1. **Verify color assignment**: Confirm K2 corresponds to color R (from inspection_colors).
2. **Identify R card positions**: Current queue is [G9, B76, B12, R19, G87, R38]. R cards are at positions 4 (R19) and 6 (R38) → BOTH_RIGHT.
3. **Apply BOTH_RIGHT rule**: Swap R cards within the right half (positions 4-6). New positions: R38 at 4, R19 at 6.
4. **Predict new queue**: [G9, B76, B12, R38, G87, R19].
5. **Cost one action**: Action is executed regardless of queue change.

## Cautions
- Ensure consistent application of rules for the same key and positional state.
- Verify position case before applying transformations; avoid assuming unobserved behavior.
- The action costs one action even if the queue remains unchanged.