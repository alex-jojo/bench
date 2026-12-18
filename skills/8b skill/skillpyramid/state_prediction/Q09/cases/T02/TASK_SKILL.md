# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when both blue cards are in the right half (positions 4-6).

## Possible Strategies
1. Identify the positions of both blue cards in the current queue.
2. Confirm the position case is BOTH_RIGHT (both cards in positions 4-6).
3. Apply the standardized movement rule for K2's BOTH_RIGHT case: rotate the first three positions clockwise.

## Retrieved Lessons
- **state-prediction-q09-h20**: For K2 (B) in BOTH_RIGHT case, pressing K2 rotates the first three positions clockwise. Example: `[\"G59\",\"R73\",\"G97\",\"B15\",\"R6\",\"B53\"]` → `[\"G97\",\"G59\",\"R73\",\"B15\",\"R6\",\"B53\"]`.
- **position-based-rearrangement**: Framework to identify position cases and apply movement rules consistently for the same key and case.

## Execution Checklist
1. **Identify Blue Card Positions**: Current queue is `["R62", "G76", "R55", "G20", "B26", "B74"]`. Blue cards are at positions 5 (B26) and 6 (B74), confirming BOTH_RIGHT case.
2. **Apply Rotation Rule**: Rotate first three positions (positions 1-3) clockwise:
   - Original positions 1-3: `["R62", "G76", "R55"]`
   - After rotation: `["R55", "R62", "G76"]`
3. **Construct Next State**: Combine rotated first three positions with unchanged positions 4-6:
   - Resulting queue: `["R55", "R62", "G76", "G20", "B26", "B74"]`

## Cautions
- Assumes correct identification of position case (BOTH_RIGHT) and verified rule table for K2's transformation.
- Actions that leave the queue unchanged still cost an action, but in this case, the rotation alters the queue.
- Verify the rotation direction matches the framework's standardized movement logic.
Current observations and environment feedback always override this skill.