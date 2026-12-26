# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map changes after pressing K2 (CD inspection pair) based on pre-press relationship classification

## Possible Strategies
1. Classify CD relationship as direct (track exists), indirect (connected via other stations), or disconnected (no path)
2. Apply K2 rule based on relationship classification:
   - Direct: Remove track connected to D (e.g., AD)
   - Indirect: Add CD track
   - Disconnected: Add track connected to D (e.g., DE)

## Retrieved Lessons
- From state-prediction-r11-h05: When CD is direct, K2 removes AD (observed in trajectory H05 step 3)
- From state-prediction-r11-h19: When CD is direct, K2 removes AD (observed in trajectory H19 step 1)
- From state-prediction-r11-h15: When CD is direct, K2 removes AD (observed in trajectory H15 step 2)

## Execution Checklist
1. Verify current tracks: AB, AC, AD, BD, BE, CD, CE
2. Classify CD relationship: Direct (CD track exists)
3. Apply K2 rule for direct relationship: Remove AD
4. Update track list by removing AD while preserving all other tracks

## Cautions
- Rule applies specifically when CD relationship is direct
- No rule table provided - relationship classification must be done without explicit rules
- Assumes consistent button behavior across states (may not hold for all scenarios)

Current observations and environment feedback always override this skill.