# Track Toggle Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single K2 button press, which toggles the CD track presence according to the inspection_pairs mapping.

## Possible Strategies
Toggle the CD track presence based on the track-toggle-inspection-pair mechanism, with verification of CD's current state before toggling.

## Retrieved Lessons
- "track-toggle-inspection-pair" establishes the core rule: pressing K2 toggles the CD track between present/absent states
- "state-prediction-r11-h19" confirms K2 toggles CD via shared mechanism but notes potential state-specific exceptions involving connected tracks (AD/DE)

## Execution Checklist
1. Confirm CD track status in current map (present in this case)
2. Toggle CD track presence (remove if present, add if absent)
3. Maintain all other tracks unchanged
4. Verify no unintended removal of AD/DE tracks if present

## Cautions
- Same button may have different effects in different initial states
- Verify CD track status before toggling to avoid errors
- State-specific exceptions may preserve connected tracks (AD/DE) even when CD is toggled

Current observations and environment feedback always override this skill.