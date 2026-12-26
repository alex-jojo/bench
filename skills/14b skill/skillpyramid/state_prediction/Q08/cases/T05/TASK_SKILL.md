# Queue Transformation Prediction for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (R) when both R cards are in positions 4-6 (BOTH_RIGHT case) using instance-specific rules.

## Possible Strategies
1. Identify both R cards in the current queue
2. Confirm they are in positions 4-6 (BOTH_RIGHT)
3. Apply the K2/BOTH_RIGHT rule: swap positions 3 and 5
4. Generate the new queue state based on this transformation

## Retrieved Lessons
- From state-prediction-q08-h05: K2 (R) - BOTH_RIGHT requires swapping positions 3 and 5 (confirmed in step H05-1)
- From state-prediction-q08-h10: K2 (R) - BOTH_RIGHT consistently swaps positions 3 and 5
- From state-prediction-q08-h20: K2 (R) - BOTH_RIGHT case (positions 4 and 6) requires swapping positions 3 and 5

## Execution Checklist
1. Verify current queue: [G57, G44, B32, R38, B44, R83]
2. Confirm R cards are at positions 4 (R38) and 6 (R83)
3. Apply rule: swap positions 3 (B32) and 5 (B44)
4. Generate new queue: [G57, G44, B44, R38, B32, R83]

## Cautions
- This rule applies only when both R cards are in positions 4-6
- Assumes deterministic transformation without environmental feedback
- Requires explicit rule table for K2/BOTH_RIGHT to ensure accuracy

Current observations and environment feedback always override this skill.