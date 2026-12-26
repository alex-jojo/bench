# Queue Rearrangement Prediction for K3 (Red, BOTH_LEFT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when both red cards are in the left half (positions 1-3) based on observed rules from prior trajectories.

## Possible Strategies
Apply the K3-BOTH_LEFT rearrangement rule: Move the first non-red card in the left half to the front, then shift the red cards right while preserving the order of the remaining queue.

## Retrieved Lessons
- **color-branch-rearrangement-strategy**: Provides the abstract framework for identifying branches and applying key-specific rules.
- **state-prediction-q02-h06**: Demonstrates the K3-BOTH_LEFT rule where the first non-R card in the left half moves to front, followed by the red cards.
- **state-prediction-q02-h03**: Confirms that K3-BOTH_LEFT involves shifting non-R cards to the front and reordering red cards.

## Execution Checklist
1. **Identify Red Cards**: Locate both red cards (R81 and R72) in the current queue.
2. **Verify BOTH_LEFT Case**: Confirm both red cards are in positions 1-3 (positions 1 and 3 in this case).
3. **Find First Non-Red in Left Half**: Identify the first non-red card in positions 1-3 (G24 at position 2).
4. **Apply K3-BOTH_LEFT Rule**: 
   - Move G24 to the front.
   - Shift the red cards (R81 and R72) to positions 2 and 3.
   - Preserve the order of the remaining cards (positions 4-6: G91, B1, B97).

## Cautions
- This rule assumes consistency with the h06 trajectory, which may not generalize to all edge cases.
- If the first non-red card is not in the left half, this rule may not apply.
- Unobserved cases (e.g., K3-BOTH_LEFT with non-red cards in different positions) require further testing.

Current observations and environment feedback always override this skill.