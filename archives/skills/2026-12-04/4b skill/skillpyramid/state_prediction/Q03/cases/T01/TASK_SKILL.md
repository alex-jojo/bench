# Predict K1 Press with G Color and BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G and case BOTH_LEFT, applying color-specific rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the queue.
2. Confirm they are in the left half (positions 1–3) for BOTH_LEFT case.
3. Swap the G cards with the cards in the right half (positions 4–6) as per the retrieved skill state-prediction-q03-h03.

## Retrieved Lessons
- **color-based-card-rearrangement**: Applies color-specific swaps based on key and case.
- **state-prediction-q03-h03**: For K1 (G) in BOTH_LEFT, swaps G cards with right half (positions 4–6).

## Execution Checklist
1. **Locate G cards**: Check positions 2 and 3 in the initial queue.
2. **Confirm case**: Both G cards are in left half (positions 1–3).
3. **Apply rearrangement**: Swap G cards (positions 2 and 3) with cards in positions 4 and 6 (R22 and B93).
4. **Resulting queue**: B13, R22, B93, G88, R23, G35.

## Cautions
- Rearrangement rules depend on color and case; queue IDs remain unchanged.
- Ensure the terminal reward is achieved if the queue matches the goal state.
- Current observations and environment feedback always override this skill.