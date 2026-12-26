# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with color G inspection and BOTH_RIGHT case, based on color-specific position-based rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Verify their positions match the BOTH_RIGHT case (positions 4-6).
3. Apply the rearrangement rule for K3 press based on the case.
4. Output the resulting queue state.

## Retrieved Lessons
- **color-specific-position-based-rearrangement-framework**: Guides the use of key presses to rearrange color pairs based on their initial positions.
- **state-prediction-q01-h06**: Pressing K3 swaps the two G cards regardless of their positions.
- **state-prediction-q01-h08**: For BOTH_RIGHT case, leave the cards unchanged if both are in the RIGHT half.

## Execution Checklist
1. **Identify G cards**: Check the current queue for the two G cards (G12 and G58).
2. **Verify positions**: Confirm G12 is in position 4 and G58 is in position 6 (both in the RIGHT half).
3. **Apply case rule**: Since the case is BOTH_RIGHT, leave the G cards unchanged.
4. **Output queue**: The queue remains the same after pressing K3.

## Cautions
- The same key and case always use the same rearrangement rule.
- Ensure the queue IDs remain unchanged only during valid swaps.
- Current observations and environment feedback always override this skill.