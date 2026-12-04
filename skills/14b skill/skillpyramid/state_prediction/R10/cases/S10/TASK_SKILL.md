# Track State Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for rail network configuration changes after button presses

## Possible Strategies
Toggle the inspection pair's track based on current presence, then determine connectivity classification for the pair before the toggle

## Retrieved Lessons
- Toggle Track Between Inspection Pair Stations (state-prediction-r10-h12): Confirmed in multiple trajectories that buttons toggle their assigned pair's track (e.g., K2 toggles CD)
- Toggle Track Between Inspection Pair Stations When Direct, Else Add Track to Connect to Pair (state-prediction-r10-h19): Supports the core toggle rule but notes exceptions that appear to be data inconsistencies

## Execution Checklist
1. Identify inspection pair from action (K2 → CD)
2. Check current track presence for CD (absent in ["AC", "AE", "BC", "BD", "BE", "CE", "DE"])
3. Toggle CD track (add it since it's absent)
4. Classify relationship between C and D before toggle:
   - Check direct connection: CD not present
   - Check indirect connection: C-B-D path exists (via BC and BD)
   - Classification: indirect

## Cautions
The same button may have different effects based on initial state; must verify current track presence before toggling. Conflicting trajectory data suggests occasional inconsistencies, but problem statement confirms button actions are limited to inspection pair tracks.

Current observations and environment feedback always override this skill.