# Queue Permutation Prediction for K1[BOTH_RIGHT]

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 when both inspected R cards are in positions 4-6 (BOTH_RIGHT branch).

## Possible Strategies
1. Identify R cards in positions 4-6
2. Apply K1[BOTH_RIGHT] permutation rule from observed patterns
3. Construct new queue state based on position mapping

## Retrieved Lessons
- From state-prediction-q11-h14: K1 with BOTH_RIGHT swaps positions 2 and 5
- From state-prediction-q11-h05: K1[BOTH_RIGHT] uses position mapping [1,5,3,4,2,6]
- From q11-key-branch-permutation-logic: Branch classification must match before applying rules

## Execution Checklist
1. Confirm R cards are in positions 4 and 6 (BOTH_RIGHT)
2. Apply position mapping [1,5,3,4,2,6] to original queue:
   - Position 1 → new position 1
   - Position 2 → new position 5
   - Position 3 → new position 3
   - Position 4 → new position 4
   - Position 5 → new position 2
   - Position 6 → new position 6
3. Construct new queue using this mapping

## Cautions
- This rule applies only when R cards are in BOTH_RIGHT positions
- Rule may vary between instances - verify with environment feedback
- If permutation results in unchanged queue, it still counts as valid action

Current observations and environment feedback always override this skill.