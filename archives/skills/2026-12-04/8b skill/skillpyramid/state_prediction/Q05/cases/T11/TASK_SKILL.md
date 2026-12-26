# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color R) when both cards are in the left half (BOTH_LEFT) based on standardized rearrangement rules.

## Possible Strategies
1. Identify the positions of both R cards in the current queue.
2. Apply the BOTH_LEFT rearrangement rule for color R, moving both cards to the right half (positions 4–6).
3. Predict the resulting queue configuration by swapping the R cards into the right half while maintaining their relative order.

## Retrieved Lessons
- **color-position-rearrangement**: Standardized rules for BOTH_LEFT (move both cards to the right half).
- **state-prediction-q05-h06**: For K2 (R), BOTH_LEFT triggers movement of R cards to the right half.
- **state-prediction-q05-h18**: Delegates to standardized rules for consistent behavior.

## Execution Checklist
1. **Identify R card positions**: Current queue has R98 (position 1) and R89 (position 2).
2. **Apply BOTH_LEFT rule**: Move both R cards to positions 4 and 5 (right half).
3. **Reconstruct queue**:
   - Left half (positions 1–3): B55 (position 3), G41 (position 4), B65 (position 5).
   - Right half (positions 4–6): R98 (position 4), R89 (position 5), G27 (position 6).
4. **Verify action cost**: One action is consumed regardless of queue change.

## Cautions
- Assumes consistent rearrangement rules for K2/R in BOTH_LEFT cases.
- No explicit rule for R card order in the right half; relative order is preserved.
- Requires confirmation of position mapping if the environment behaves differently.