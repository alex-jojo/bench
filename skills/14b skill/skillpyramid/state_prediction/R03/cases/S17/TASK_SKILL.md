# Track Modification Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press, based on the pre-press relationship (direct/indirect/disconnected) of the button's assigned inspection pair.

## Possible Strategies
1. Classify the inspection pair relationship (direct/indirect/disconnected) using the current track map
2. Apply rule-based edit based on relationship:
   - Direct: Remove a track connected to inspection pair stations (A or B for K1)
   - Indirect: Remove a track from the existing indirect path
   - Disconnected: Add a track connecting one of the pair's stations to another station
3. Generate updated track map by applying the edit while preserving all other tracks

## Retrieved Lessons
- From **state-prediction-r03-h02**: When inspection pair AB is direct, pressing K1 removes a track connected to A or B (e.g., AD in observed trajectory)
- From **track-modification-abstract-r03**: Button actions depend on pre-press relationship, with direct relationships often triggering removal of existing tracks connected to inspection pair stations

## Execution Checklist
1. **Classify inspection pair AB relationship**:
   - Direct: AB track exists (present in before state)
   - Indirect: No direct AB track but connected via other stations (e.g., A-C-B)
   - Disconnected: No path between A and B

2. **Apply rule-based edit**:
   - For **direct** relationship (AB exists): 
     - Remove a track connected to A or B (e.g., AD, AE, AC, BC, BD, BE)
     - Based on observed patterns, AD is a likely candidate for removal

3. **Generate updated track map**:
   - Remove the identified track from the before state
   - Preserve all other tracks

## Cautions
- Rule table not provided - assuming standard direct→remove logic based on observed patterns
- Same action may have different effects in different states (environment dependency)
- Specific track to remove depends on current map state and may vary beyond observed patterns

Current observations and environment feedback always override this skill.