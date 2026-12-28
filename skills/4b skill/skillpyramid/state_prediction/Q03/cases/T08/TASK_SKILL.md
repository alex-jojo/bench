# Color-Based Queue Prediction for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Red) with BOTH_LEFT case, applying the color-based rearrangement rule.

## Possible Strategies
1. Map K2 to its inspection color (Red).
2. Locate both Red cards in the current queue.
3. Verify their positions match the BOTH_LEFT case (both in positions 1–3).
4. Apply the rearrangement rule for K2 with BOTH_LEFT: swap the first card with the sixth.
5. Generate the resulting queue state.

## Retrieved Lessons
- **K2 (R) - BOTH_LEFT**: Swap the first card with the sixth card (as per state-prediction-q03-h09).
- **BOTH_LEFT rule consistency**: The same key and case always use the same rearrangement rule.
- **Queue preservation**: The six distinct card IDs must remain unchanged.

## Execution Checklist
1. **Identify color**: K2 corresponds to Red (R).
2. **Locate Red cards**: Check positions 1–3 for both R cards.
3. **Verify case**: Confirm both R cards are in positions 1–3 (BOTH_LEFT).
4. **Apply rule**: Swap the first card (position 1) with the sixth card (position 6).
5. **Generate new queue**: Rearrange the queue according to the swap.

## Cautions
- Ensure the same key and case always use consistent rearrangement rules.
- Verify that the queue remains unchanged if the cards are already in the correct positions (though this case is not applicable here).
- The rule for K2 (R) in BOTH_LEFT is derived from observed trajectories and may require further testing for edge cases.

Current observations and environment feedback always override this skill.