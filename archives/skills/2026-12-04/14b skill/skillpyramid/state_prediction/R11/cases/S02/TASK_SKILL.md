# Track Toggle K2 CD State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (which toggles CD track presence) while preserving all other tracks

## Possible Strategies
Toggle CD track presence based on inspection_pairs mapping for K2, with verification of current state and preservation of other tracks

## Retrieved Lessons
- track-toggle-inspection-pair: Toggle track presence between assigned inspection pair stations (AB, CD, or BE)
- state-prediction-r11-h19: Button K2 toggles CD track presence via shared mechanism with state-specific exceptions (AD/DE preservation)

## Execution Checklist
1. Confirm current track map contains CD (present in initial observation)
2. Execute K2 press to remove CD track (toggle logic: remove if present, add if absent)
3. Verify all other tracks (AB, AC, AD, BD, BE, CE) remain unchanged
4. Note: AD track presence does not affect CD toggle per standard rules

## Cautions
- Toggle behavior depends on current state (CD present → removed)
- Other tracks remain unchanged regardless of CD status
- State-specific exceptions (AD/DE preservation) may not apply here unless explicitly triggered

Current observations and environment feedback always override this skill.