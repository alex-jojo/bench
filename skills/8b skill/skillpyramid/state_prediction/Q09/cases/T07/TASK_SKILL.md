# Predict K2 Both-Left Queue Transformation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when both blue cards are in the left half (positions 1–3) using color-specific movement rules.

## Possible Strategies
1. Confirm both blue cards are in positions 1–3 (BOTH_LEFT case).
2. Apply the rearrangement rule for K2 (B) in BOTH_LEFT case: move the rightmost blue card to position 6.
3. Execute the transformation on the current queue.

## Retrieved Lessons
- **state-prediction-q09-h04**: For K2 (B) in BOTH_LEFT case, pressing K2 moves the rightmost blue card to position 6.
- **state-prediction-q09-h16**: K2 (B) in BOTH_LEFT case involves moving the rightmost blue card to position 6.
- **position-based-rearrangement**: Use position-based case detection to verify the initial state.

## Execution Checklist
1. **Verify Position Case**: Confirm both blue cards are in positions 1–3.
   - Current queue: `["B3", "G90", "B80", "G96", "R52", "R90"]`
   - Blue cards at positions 1 (B3) and 3 (B80) → BOTH_LEFT case.

2. **Apply Rule for K2 (B) - BOTH_LEFT**:
   - Move the rightmost blue card (B80 at position 3) to position 6.
   - Shift cards from positions 2–5 left by one to accommodate the move.

3. **Construct Next State**:
   - Original positions 2–5: `["G90", "G96", "R52", "R90"]`
   - After shifting left: `["G90", "G96", "R52", "R90"]` (positions 2–5)
   - Insert moved B80 at position 6.

4. **Final Queue**:
   - Resulting queue: `["B3", "G90", "G96", "R52", "R90", "B80"]`

## Cautions
- Assumes consistent application of the rule for K2 (B) in BOTH_LEFT case.
- Confirms the rule from observed examples (e.g., state-prediction-q09-h04).
- Actions that leave the queue unchanged still cost an action, but this rule explicitly changes the queue.
Current observations and environment feedback always override this skill.