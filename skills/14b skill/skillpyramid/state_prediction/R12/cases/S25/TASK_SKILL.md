# Track Edit Prediction for K3 (BE Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track modifications resulting from pressing K3 when the BE inspection pair is disconnected (no route exists between B and E).

## Possible Strategies
1. Classify pre-press relationship of BE as disconnected (no tracks present)
2. Apply K3's rule for disconnected state: add a track connecting B to another station (BD based on pattern)
3. Update track map with resulting change while preserving all other tracks

## Retrieved Lessons
- From state-prediction-r12-h12: When BE is disconnected, add BD (observed in trajectory H12 step 4)
- From state-prediction-r12-h02: When BE is disconnected, add BD (observed in trajectory H02 step 5)
- From state-prediction-r12-h05: When BE is disconnected, add BD (observed in trajectory H05 step 5)

## Execution Checklist
1. Confirm initial track state is empty (no tracks present)
2. Determine BE relationship: disconnected (no tracks, no routes)
3. Apply K3's edit rule for disconnected BE: add BD
4. Final track map: [BD]

## Cautions
- Requires explicit rule table for action-relationship mappings which is not provided in the task context
- Pattern-based inference may not account for environment-specific edge cases
- Always verify against actual environment feedback when available

Current observations and environment feedback always override this skill.