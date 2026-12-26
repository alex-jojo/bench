# Queue Prediction for K1 Press (Split Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 (which inspects color G) when the two G cards are in a SPLIT configuration (one in positions 1-3, one in positions 4-6).

## Possible Strategies
1. Identify the two G cards in the current queue
2. Confirm they are in a SPLIT configuration (one in left half, one in right half)
3. Apply the instance-specific rule for K1/SPLIT: swap positions 1 and 4
4. Compute the resulting queue configuration

## Retrieved Lessons
- The color-position-inspection-and-action skill provides the atomic logic for identifying card positions and configurations
- State-prediction-q08-h05 confirms the instance-specific rule for K1/SPLIT is to swap positions 1 and 4
- State-prediction-q08-h16 validates this rule as swapping the first element of the left half with the first element of the right half

## Execution Checklist
1. Verify the current queue contains exactly two G cards
2. Confirm one G card is in positions 1-3 and the other in positions 4-6
3. Execute the swap operation between positions 1 and 4
4. Return the new queue configuration after the swap

## Cautions
- This rule is specific to instance Q08 and may not apply to other instances
- The same key/configuration combination must produce consistent results across instances
- Do not assume this rule applies to other keys (K2, K3) or configurations (BOTH_LEFT, BOTH_RIGHT)

Current observations and environment feedback always override this skill.