# Predict Queue After K2 Press with Both Left Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color G) with a positional case of BOTH_LEFT, which requires rearranging the two G cards in the first three positions.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Confirm they are in positions 1–3 (BOTH_LEFT case).
3. Apply the color-specific rearrangement rule for K2 and BOTH_LEFT case.
4. Generate the predicted queue state after the rearrangement.

## Retrieved Lessons
- **color-specific-key-driven-card-rearrangement-based-on-positional-cases**: Rearranges cards based on their initial positions (BOTH_LEFT, BOTH_RIGHT, SPLIT) for K2 (G).
- **state-prediction-q12-h09**: When both cards are in the same half (BOTH_LEFT), swap them.

## Execution Checklist
1. **Identify G Cards**: Check the current queue for the two G cards. In the given queue: G91 (position 2), G68 (position 3).
2. **Confirm Positional Case**: Both G cards are in positions 1–3 → BOTH_LEFT.
3. **Apply Rearrangement Rule**: Swap the two G cards in the same half (positions 2 and 3).
4. **Modify Queue**: Swap G91 (position 2) and G68 (position 3).

## Cautions
- Ensure the same rearrangement rule is applied consistently for K2 and BOTH_LEFT case.
- Account for action cost even if the queue remains unchanged.
- Verify that the predicted queue matches the expected rearrangement logic.

Current observations and environment feedback always override this skill.