# Queue Permutation Prediction for K3 (BOTH_LEFT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when both blue cards are in the left half (positions 1-3) in the Q11 instance.

## Possible Strategies
1. Identify blue card positions in the current queue
2. Confirm BOTH_LEFT configuration (both blue cards in positions 1-3)
3. Apply K3's specific permutation rule for BOTH_LEFT configuration

## Retrieved Lessons
- From **state-prediction-q11-h16**: When K3 is pressed with both blue cards in positions 1-3, positions 1 and 4 are swapped.
- From **q11-key-branch-permutation-logic**: Branch classification must be confirmed before applying any permutation rule.

## Execution Checklist
1. Verify the current queue contains exactly two blue cards
2. Confirm both blue cards are in positions 1-3 (BOTH_LEFT case)
3. Swap positions 1 and 4 in the queue
4. Maintain all other card positions unchanged

## Cautions
- This rule applies only to K3 with BOTH_LEFT configuration
- No evidence exists for K3 with BOTH_LEFT in other trajectories
- Always verify branch classification before applying permutation rules

Current observations and environment feedback always override this skill.