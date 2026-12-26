# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color B) with the case BOTH_RIGHT, applying color-position rearrangement rules.

## Possible Strategies
1. Identify B cards in the current queue.
2. Confirm they are in the RIGHT_HALF (positions 4–6).
3. Apply the BOTH_RIGHT rule: move B cards to the LEFT_HALF (positions 1–3).
4. Generate the predicted queue state.

## Retrieved Lessons
- **key-color-position-rearrangement**: Rearrange cards based on color and position (BOTH_LEFT → right half, BOTH_RIGHT → left half).
- **state-prediction-q06-h19**: For BOTH_RIGHT, move cards to the left half.
- **state-prediction-q06-h07**: K2 (B) in BOTH_RIGHT swaps cards, but rules may vary.

## Execution Checklist
1. **Identify B cards**: Check current queue for B cards.
   - Current queue: R71, G58, G46, **B93**, R40, **B70**.
   - B cards at positions 4 and 6 → RIGHT_HALF.

2. **Confirm case**: Both B cards in RIGHT_HALF → apply BOTH_RIGHT rule.

3. **Apply rearrangement**:
   - Move B cards to LEFT_HALF (positions 1–3).
   - Swap B93 and B70 with cards in LEFT_HALF (R71, G58, G46).

4. **Generate predicted queue**:
   - New LEFT_HALF: B93, B70, R71.
   - New RIGHT_HALF: G58, G46, R40.
   - Final queue: **B93**, **B70**, **R71**, **G58**, **G46**, **R40**.

## Cautions
- Assumes consistent color-position rules.
- May fail if queue state changes unexpectedly.
- Verify that the B cards are indeed moved to the left half as per the rule.