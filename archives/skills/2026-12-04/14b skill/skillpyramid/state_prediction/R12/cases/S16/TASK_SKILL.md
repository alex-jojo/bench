# Track Toggle Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K1 button, which is assigned to inspect stations A and B, given the initial track configuration.

## Possible Strategies
1. Classify the pre-press relationship between A and B (direct/indirect/disconnected)
2. Apply the K1 button's toggle effect based on the relationship classification
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r12-h02: K1 removes AB track if present (observed in trajectory H02)
- From state-prediction-r12-h03: K1 may add AE track (but this appears inconsistent with AB inspection pair)
- From state-prediction-r12-h13: K1 may toggle AB track (add if absent, remove if present)

## Execution Checklist
1. Check initial track list: AB is present
2. Classify A-B relationship: Direct (track AB exists)
3. Apply K1 button effect: Remove AB track (based on H02 observation)
4. Maintain all other tracks: AD, AE, BC, BD, BE, CE remain unchanged

## Cautions
- K1 behavior may vary between removing AB or adding AE depending on context
- Same button may have different effects in different states
- Verify initial track presence for AB before applying toggle

Current observations and environment feedback always override this skill.