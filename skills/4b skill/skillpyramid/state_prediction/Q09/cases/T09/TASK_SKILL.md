# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with the color G and positional case BOTH_LEFT, based on color-based rearrangement rules.

## Possible Strategies
1. Identify the color (G) for K3.
2. Locate both G cards in the current queue.
3. Apply the BOTH_LEFT case to rearrange them to the opposite half (right).
4. Predict the resulting queue state.

## Retrieved Lessons
- **key-driven-color-position-rearrangement**: Color-based rearrangement logic where both cards in the same half move to the opposite.
- **state-prediction-q09-h10**: Key press effects move color pairs to the opposite half when both are in the same half.
- **state-prediction-q09-h07**: Position-case handling where BOTH_LEFT cards move to the right.

## Execution Checklist
- **Confirm K3's color (G)**: Verified from inspection_colors.
- **Locate G cards**: Current queue has G25 (pos 1) and G11 (pos 2), both in the left half (BOTH_LEFT).
- **Apply BOTH_LEFT case**: Move G cards to the right half.
- **Predict queue**: After rearrangement, G cards occupy positions 4 and 5, pushing existing right-half cards (B98, B85, R38) to the right.

## Cautions
- The press may leave the queue unchanged if the case already satisfies the condition. Always verify the action's effect against the current state.
- The predicted outcome assumes the rule applies consistently, though exceptions may exist in specific cases.

Current observations and environment feedback always override this skill.