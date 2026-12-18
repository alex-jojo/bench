# Track Map Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by evaluating the pre-press relationship of inspection pair CD and applying the button's toggle effect.

## Possible Strategies
1. Classify the pre-press relationship of CD (direct/indirect/disconnected)
2. Apply K2's toggle operation to the CD track
3. Generate the updated track list

## Retrieved Lessons
- **state-prediction-r11-h05**: K2 removes CD if it's direct, adds CD if disconnected
- **state-prediction-r11-h16**: K2 toggles CD track presence
- **state-prediction-r11-h13**: For K2, direct relationship triggers CD removal

## Execution Checklist
1. **Verify current tracks**: Confirm CD is present in initial state
2. **Classify relationship**: Since CD track exists, relationship is "direct"
3. **Apply toggle**: Remove CD track as per K2's effect
4. **Generate result**: All tracks except CD remain

## Cautions
- Assumes consistent button behavior based on pre-press state
- Does not account for indirect path modifications beyond inspection pair
- Final tracks will exclude CD due to direct relationship

Current observations and environment feedback always override this skill.