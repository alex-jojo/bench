# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press affecting an inspection pair

## Possible Strategies
1. Identify the button-affected track pair (K1=AB, K2=CD, K3=BE)
2. Check if the track is present in the current map
3. Toggle its presence (add if absent, remove if present)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- From "state-prediction-r02-h03": Button presses toggle the track between their assigned inspection pair (K1 toggles AB, K2 toggles CD, K3 toggles BE)
- From "state-prediction-r02-h13": Confirmed that K1 toggles AB track directly in multiple observed steps

## Execution Checklist
1. Verify current track presence for AB (inspection pair of K1)
   - Current tracks include AB (present)
2. Apply toggle operation for AB
   - Remove AB from the track list
3. Maintain all other tracks (AC, AD, AE, BD, BE, CE, DE)
4. Classify relationship between A and B before press
   - Direct (AB track exists)

## Cautions
- Same button may have different effects based on initial state
- Must verify current track presence before toggling
- Some trajectories show anomalies where other tracks change, but this skill assumes only the inspection pair track is toggled

Current observations and environment feedback always override this skill.