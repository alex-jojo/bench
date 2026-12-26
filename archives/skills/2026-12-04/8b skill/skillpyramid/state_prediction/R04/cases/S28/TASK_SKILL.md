# Track Map Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map state and classification of station pair CD after pressing K2, using track toggling rules and connectivity analysis.

## Possible Strategies
1. Verify CD track existence in current state (absent)
2. Apply K2 toggle to add CD track
3. Analyze connectivity using track-relationship-classifier
4. Confirm post-press track configuration and classification

## Retrieved Lessons
- **state-prediction-r04-h11** confirms K2 (CD) is classified as indirect in the initial state
- **button-toggle-with-classifier** establishes K2 toggles CD track
- **track-relationship-classifier** determines relationships based on existing tracks

## Execution Checklist
- **Verify Initial State**: Confirm CD is absent from current tracks
- **Apply Toggle**: Press K2 to add CD track
- **Analyze Connectivity**: Check if CD becomes direct (track exists) or remains indirect (connected via other tracks)
- **Confirm Post-Press State**: Verify new track configuration includes CD

## Cautions
- Assumes no other track changes during the press
- Requires accurate initial state verification
- Indirect paths may change with new track additions

Current observations and environment feedback always override this skill.