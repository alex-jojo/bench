# Track Map Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing K2 by analyzing the pre-press relationship of inspection pair CD and applying the button's track toggle operation.

## Possible Strategies
1. Classify the pre-press relationship of CD (direct/indirect/disconnected)
2. Apply K2's track toggle operation based on the classification
3. Generate the post-press track map

## Retrieved Lessons
- **state-prediction-r11-h05**: K2 removes CD if the pre-press relationship is direct
- **state-prediction-r11-h08**: Direct relationship triggers removal of inspection pair track for K2
- **state-prediction-r11-h16**: K2 toggles CD track presence

## Execution Checklist
- **Classify CD relationship**: CD has a direct track (present in current tracks)
- **Apply K2 operation**: Remove CD track (direct relationship)
- **Generate post-press map**: Remove CD from current tracks

## Cautions
- Assumes consistent button behavior based on pre-press relationship classification
- Requires accurate pre-press relationship classification
- No other track changes are applied besides the targeted edit

Current observations and environment feedback always override this skill.