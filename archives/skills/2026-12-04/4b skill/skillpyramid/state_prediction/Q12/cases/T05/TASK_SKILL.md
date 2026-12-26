# Predict Queue After K2 Press with G Case: BOTH_LEFT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with color G and case BOTH_LEFT, based on the initial queue configuration and color-specific rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the initial queue.
2. Confirm their positions (BOTH_LEFT: both in positions 1–3).
3. Apply K2's rearrangement rule for BOTH_LEFT: move the left G to the right half and the right G to the end of the queue.
4. Generate the predicted queue after the rearrangement.

## Retrieved Lessons
- **color-specific-key-driven-card-rearrangement**: Rearrangement depends on the key's color and positional case (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q12-h09**: For K2 (G) in BOTH_LEFT, move the left G to the right and the right G to the end.
- **state-prediction-q12-h19**: K2 (G) in BOTH_LEFT moves left G to the right and right G to the end.

## Execution Checklist
1. **Identify G Cards**: Locate the two G cards in the initial queue.
   - Current queue: G63 (pos 1), R15 (pos 2), G37 (pos 3), B38 (pos 4), B64 (pos 5), R55 (pos 6).
   - G cards are at positions 1 and 3 → BOTH_LEFT case.

2. **Apply K2 Rule for BOTH_LEFT**:
   - Move the left G (G63 at pos 1) to the right half (positions 4–6).
   - Move the right G (G37 at pos 3) to the end of the queue (pos 6).

3. **Modify Queue**:
   - New queue: [R15, B38, B64, G63, R55, G37].

4. **Verify**:
   - Confirm G cards are now at positions 4 and 6 (both in the right half).
   - Ensure the queue has six distinct cards with two of each color.

## Cautions
- Assumes the rule for K2 in BOTH_LEFT is to move the left G to the right and the right G to the end.
- If the environment reveals different behavior, adjust the rule accordingly.
- The same key and case must use the same rearrangement rule across all steps.
- Pressing a key that leaves the queue unchanged still costs an action.