# Track Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (AB pair) and classify AB's state (direct/indirect/disconnected) based on the current track configuration.

## Possible Strategies
1. Analyze the current track state to determine AB's classification before the press.
2. Toggle the AB track via K1 press (add if absent, remove if present).
3. Validate the new track configuration and reclassify AB.

## Retrieved Lessons
- **Track Toggle Logic**: K1 toggles the AB track (state-prediction-r07-h17).
- **Connectivity Classification**: AB is indirect if no direct track but connected via other stations (state-prediction-r07-h12).
- **State Transition Validation**: Ensure the toggle aligns with the inspection pair's mapping (state-prediction-r07-h16).

## Execution Checklist
1. **Current State Check**: 
   - Inspect existing tracks: AC, AD, BC, BD, CD, CE, DE.
   - AB is not present, but A-B is connected via C/D (indirect).

2. **Toggle AB Track**: 
   - Add AB track (since it's absent).
   - Updated tracks: AC, AD, AB, BC, BD, CD, CE, DE.

3. **Reclassify AB**: 
   - Direct: AB track exists.
   - Verify no other changes (K1 only affects AB per inspection pair rules).

## Cautions
- Button press effects depend on current track state; verify toggle direction based on existing tracks.
- Anomalies (e.g., unrelated track modifications) may occur in some states, but K1 strictly toggles AB per inspection pair rules.
- Current observations override skill logic; adjust if trajectory data contradicts expected outcomes.

Current observations and environment feedback always override this skill.