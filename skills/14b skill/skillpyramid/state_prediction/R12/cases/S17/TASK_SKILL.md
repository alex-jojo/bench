# Track Edit Prediction for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1, considering the pre-press relationship between stations A and B.

## Possible Strategies
1. Determine the relationship between A and B (direct/indirect/disconnected) from the current track list
2. Apply K1's predefined edit rule based on the identified relationship
3. Compute the resulting track configuration by modifying the current tracks

## Retrieved Lessons
- From **state-prediction-r12-h12**: When AB is direct, remove BE track (observed in trajectory H12 step 3)
- From **state-prediction-r12-h02**: When AB is direct, remove BE track (observed in trajectory H02 step 3)
- From **state-prediction-r12-h20**: When AB is direct, remove AB track (observed in trajectory H20 step 6) - but this appears to be an exception
- From **state-prediction-r12-h08**: When AB is direct, remove CE track (observed in trajectory H08 step 3) - but this appears to be inconsistent

## Execution Checklist
1. Analyze current tracks: AB, AC, AD, AE, BC, BD, BE, CE
2. Determine AB relationship:
   - Direct (AB track exists)
3. Apply K1 rule for direct AB relationship:
   - Remove BE track (based on majority evidence from H12 and H02)
4. Compute resulting tracks:
   - All current tracks except BE

## Cautions
- Multiple conflicting rules exist for K1 when AB is direct (remove BE vs. remove AB vs. remove CE)
- The correct rule depends on the specific instance's rule table, which is not provided
- The most consistent rule across multiple trajectories is to remove BE when AB is direct
- If the rule table specifies a different target track, this prediction may be incorrect

Current observations and environment feedback always override this skill.