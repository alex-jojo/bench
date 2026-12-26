# Queue Transformation Prediction for K1 (G) - BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (which inspects color G) when both G cards are in positions 1-3 (BOTH_LEFT configuration).

## Possible Strategies
Apply the deterministic rearrangement rule specific to K1 and BOTH_LEFT configuration. Based on instance-specific rules, this involves:
1. Identifying the two G cards in positions 1-3
2. Applying the position mapping [1, 2, 4, 5, 6, 3] to the queue

## Retrieved Lessons
- **key-branch-rearrangement-framework-for-queue-transformation**: Provides the abstract framework for deterministic transformations based on key-color pairs and configuration branches.
- **state-prediction-q08-h10**: Confirms that for K1 with BOTH_LEFT configuration, the rearrangement rule [1, 2, 4, 5, 6, 3] is applied.

## Execution Checklist
1. Verify the current queue has two G cards in positions 1-3 (BOTH_LEFT case)
2. Apply the K1-BOTH_LEFT rearrangement rule: 
   - New position 1 = original position 1
   - New position 2 = original position 2
   - New position 3 = original position 4
   - New position 4 = original position 5
   - New position 5 = original position 6
   - New position 6 = original position 3

## Cautions
- This rule applies only when both G cards are in positions 1-3 (BOTH_LEFT)
- The rule [1, 2, 4, 5, 6, 3] is specific to this configuration and may not apply to other branches
- Always validate against instance-specific rules when multiple configurations are possible

Current observations and environment feedback always override this skill.