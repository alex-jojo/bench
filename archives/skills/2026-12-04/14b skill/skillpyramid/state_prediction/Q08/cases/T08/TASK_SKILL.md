# Queue State Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (color R) when both R cards are in the left half (positions 1-3) in instance Q08.

## Possible Strategies
1. Identify both R cards in the current queue
2. Confirm they are in positions 1-3 (BOTH_LEFT case)
3. Apply instance-specific rule for K2 in BOTH_LEFT configuration
4. If no explicit rule exists, assume no change to queue

## Retrieved Lessons
- From "color-position-inspection-and-action": 
  - Must first validate card positions and configuration
  - Same key/configuration always applies same rule
- From "state-prediction-q08-h16": 
  - K2 in SPLIT case moves right R card to left half
  - No explicit rule for K2 in BOTH_LEFT
- From "state-prediction-q08-h05": 
  - K2 in SPLIT case swaps positions 3 and 5
  - No rule defined for K2 in BOTH_LEFT

## Execution Checklist
1. Confirm current queue: [R92, R18, B80, G1, B82, G80]
2. Identify R cards: R92 (pos1), R18 (pos2)
3. Validate BOTH_LEFT configuration (both in positions 1-3)
4. Check instance-specific rules for K2 in BOTH_LEFT
   - No rule defined in retrieved skills
5. Apply default behavior: No change to queue
   - Since no rule is defined for this configuration

## Cautions
- No explicit rule defined for K2 in BOTH_LEFT configuration
- Assumes no action is taken when no rule is defined
- Environment feedback should override this prediction if rules differ

Current observations and environment feedback always override this skill.