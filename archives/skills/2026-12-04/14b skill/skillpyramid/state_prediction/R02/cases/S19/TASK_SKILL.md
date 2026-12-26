# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for rail network track configuration after a single button press, including relationship classification of the target pair before the press.

## Possible Strategies
1. Identify the button's assigned station pair (K2 → CD)
2. Check if the target track (CD) exists in the current map
3. Toggle the track's presence (add if absent, remove if present)
4. Maintain all other tracks unchanged
5. Classify the target pair's relationship (direct/indirect/disconnected) before the press

## Retrieved Lessons
- From state-prediction-r02-h03: Button presses toggle only the track between their assigned pair (K2 → CD)
- From state-prediction-r02-h04: K2 toggles CD's presence (add if absent, remove if present)
- From state-prediction-r02-h13: Relationship classification requires checking both direct and indirect connectivity

## Execution Checklist
1. Confirm current tracks: AB, AC, AD, BC, BD, CE, DE
2. Check for CD in current tracks → Not present
3. Toggle CD: Add CD to the track list
4. Maintain all other tracks unchanged
5. Classify CD relationship before press:
   - Direct: No (no CD track)
   - Indirect: Yes (C-E-D path exists)
   - Disconnected: No

## Cautions
- Only the target pair's track (CD) should be modified
- Connectivity classification requires checking all possible paths
- Same button may have different effects depending on current state (add vs. remove)
- Ensure no other tracks are modified besides the target pair

Current observations and environment feedback always override this skill.