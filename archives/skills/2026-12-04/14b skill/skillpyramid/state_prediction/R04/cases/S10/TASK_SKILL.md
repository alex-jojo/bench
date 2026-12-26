# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a button press that toggles the inspection pair track based on pre-press relationship classification

## Possible Strategies
1. Evaluate pre-press relationship between inspection pair (CD for K2)
2. Toggle CD track based on relationship classification (add if indirect, remove if direct)
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From track-toggle-inspection-pair: Toggle CD track based on pre-press relationship (add if indirect, remove if direct)
- From state-prediction-r04-h07: K2 toggles CD track state based on pre-press connectivity
- From state-prediction-r04-h03: No secondary modifications needed for this case (CD is indirectly connected, not disconnected)

## Execution Checklist
1. Check current track list for CD presence (absent in this case)
2. Evaluate connectivity between C and D:
   - Direct: CD track exists (no)
   - Indirect: Connected via other stations (C-B-D and C-E-D)
   - Disconnected: No route exists (no)
3. Classify as indirect connection
4. Toggle CD track by adding it (since it was absent)
5. Maintain all other tracks (AC, AE, BC, BD, BE, CE, DE)

## Cautions
- Same button may have different effects in different states
- Requires accurate pre-press relationship classification
- No secondary track modifications needed for this specific case

Current observations and environment feedback always override this skill.