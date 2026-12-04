# Predict Track Toggle After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map after pressing K1 button (AB pair) in a five-station network.

## Possible Strategies
1. Verify initial presence of AB track
2. Toggle AB track (remove if present, add if absent)
3. Maintain all other tracks unchanged

## Retrieved Lessons
- Toggle logic for assigned pair tracks (state-prediction-r10-h17): Pressing K1 toggles AB track between present/absent states
- Direct connection toggle priority (state-prediction-r10-h19): When pair is directly connected (AB present), pressing K1 removes the track
- Inspection pair station track toggling (state-prediction-r10-h12): K1 exclusively affects AB track

## Execution Checklist
1. Confirm initial track configuration contains AB
2. Remove AB track from the map
3. Ensure no other tracks are modified
4. Verify final configuration matches expected state

## Cautions
- Same button may have different effects in different states; verify initial presence before toggling
- Do not alter tracks outside the inspection pair (AB)
- Conflicting trajectory examples suggest potential environment inconsistencies, but problem statement restricts changes to assigned pair only

Current observations and environment feedback always override this skill.