# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one K2 button press by analyzing the pre-press relationship between stations C and D.

## Possible Strategies
1. Analyze current tracks to determine if C and D are directly connected, indirectly connected, or disconnected
2. Apply the rule-defined edit for K2 based on the relationship classification
3. Compute the resulting track configuration by applying the edit to the current tracks

## Retrieved Lessons
- From state-prediction-r08-h13: When K2 is pressed and CD is indirectly connected (connected via other stations), the action is to remove BC
- From state-prediction-r08-h02: Consistent rule for K2 when CD is indirect - remove BC
- From state-prediction-r08-h15: K2 actions depend on the inspection pair's relationship state

## Execution Checklist
1. Verify current tracks: AB, AD, AE, BC, BD, BE, CE, DE
2. Check connectivity between C and D:
   - Direct connection? No CD track exists
   - Indirect connection? C-B-D path exists
   - Disconnected? No, since C-B-D connects them
3. Classify relationship as "indirect"
4. Apply K2 rule for indirect relationship: Remove BC track
5. Compute resulting tracks: All original tracks except BC

## Cautions
- Assumes consistent button behavior across states as observed in training data
- Requires explicit rule table for precise edits (not all relationships have been tested)
- The choice of track to edit (BC in this case) depends on the specific relationship state and may vary for different scenarios

Current observations and environment feedback always override this skill.