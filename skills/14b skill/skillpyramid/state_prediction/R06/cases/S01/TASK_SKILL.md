# Track State Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for railway network after pressing K2 button (inspection pair CD)

## Possible Strategies
Toggle the presence of CD track based on current state while preserving all other tracks. Classification of CD relationship is determined before the press.

## Retrieved Lessons
- From state-prediction-r06-h04: Button actions can toggle specific tracks (e.g., K2 removing AC when CD was indirect)
- From state-prediction-r06-h17: Button press effects modify only the inspection pair track when consistent
- From state-prediction-r06-h18: Track state changes follow deterministic toggle rules for inspection pairs

## Execution Checklist
1. Verify current track configuration: AB, AC, AD, AE, BD, CD, CE
2. Determine CD track state: Track CD is present
3. Toggle CD track: Remove CD (since it's present)
4. Maintain other tracks: Preserve AB, AC, AD, AE, BD, CE
5. Classify CD relationship before press: Direct (track CD exists between C and D)

## Cautions
Same button may have different effects in different initial states. Requires checking current track configuration before predicting. Some trajectories show inconsistent behavior where K2 affects other tracks, but this skill assumes deterministic toggle of the inspection pair track.

Current observations and environment feedback always override this skill.