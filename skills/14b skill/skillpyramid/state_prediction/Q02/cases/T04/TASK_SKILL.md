# Queue Rearrangement for K3 (Red) - BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (which inspects red cards) when both red cards are in the right half (positions 4-6) of the queue.

## Possible Strategies
1. Identify the positions of both red cards in the current queue
2. Confirm they are in positions 4-6 (BOTH_RIGHT case)
3. Apply the K3 rearrangement rule for this branch: move the first red card (position 4) to the front, then shift the first three cards (positions 1-3) to positions 2-4, keeping the last two cards (positions 5-6) in their relative order

## Retrieved Lessons
- From **state-prediction-q02-h06**: K3's BOTH_RIGHT rule moves the first red card (position 4) to front, then shifts positions 1-3 to 2-4
- From **color-branch-rearrangement-strategy**: Branch identification must precede transformation, and rules are key-specific

## Execution Checklist
1. **Identify Red Cards**: Locate both red cards in the current queue (G9, B40, G36, R58, B9, R25)
   - Red cards are at positions 4 (R58) and 6 (R25)
2. **Verify Branch**: Confirm both red cards are in positions 4-6 (BOTH_RIGHT)
3. **Apply K3 Rule for BOTH_RIGHT**:
   - Move R58 (position 4) to front
   - Shift original positions 1-3 (G9, B40, G36) to positions 2-4
   - Maintain original positions 5-6 (B9, R25) in their order

## Cautions
- This rule assumes the K3-BOTH_RIGHT permutation is consistent with the example in state-prediction-q02-h06
- If the red cards are not in BOTH_RIGHT positions, this rule does not apply
- No explicit rules are provided for K3 when red cards are in SPLIT positions

Current observations and environment feedback always override this skill.