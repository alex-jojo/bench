# Button Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after a button press and classify the pre-press relationship between inspection pair stations.

## Possible Strategies
1. Verify current track existence for inspection pair (AB for K1)
2. Apply toggle operation to AB track (remove since it exists)
3. Predict resulting track configuration by excluding AB
4. Classify pre-press relationship based on track state and connectivity

## Retrieved Lessons
- Button presses toggle the inspection pair's track (AB for K1)
- Pre-press relationship classification depends on track presence and alternative routes
- Track removal requires checking connectivity through remaining tracks

## Execution Checklist
- Confirm AB track exists in current state (yes)
- Remove AB track (toggled by K1 press)
- Verify remaining tracks: AC, AD, AE, BC, BD, CD
- Classify pre-press relationship: direct (AB track exists)
- Ensure no unintended edits to non-inspection-pair tracks

## Cautions
- Assumes consistent button behavior across states
- Requires accurate initial track state verification
- Post-press connectivity may change through alternative routes
- Anomalies in trajectory data are considered untested edge cases

Current observations and environment feedback always override this skill.