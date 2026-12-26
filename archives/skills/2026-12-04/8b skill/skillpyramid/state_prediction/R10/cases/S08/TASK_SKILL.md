# Track Map Prediction Before Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the connectivity state of a station pair before applying a button press, considering track toggles and existing connections.

## Possible Strategies
1. Identify the inspection pair assigned to the button (K2 → CD).
2. Check if the direct track between CD exists in the current map.
3. Determine connectivity type (direct/indirect/disconnected) based on track presence and indirect routes.
4. Account for the button press's effect on the track state.

## Retrieved Lessons
- **track-toggle-classification**: Prioritize direct track presence for classification. If absent, check for indirect routes but only consider direct track toggles for classification.

## Execution Checklist
- **Input**: Current tracks [AB, AC, BC, BD, CE, DE], button K2 (CD pair).
- **Step 1**: Confirm CD is not in current tracks (direct track absent).
- **Step 2**: Verify indirect route via B (C-B-D exists).
- **Step 3**: Classify as **indirect** (no direct track but connected via B).
- **Step 4**: Note K2 will toggle CD track (add it).

## Cautions
- Assumes button press toggles the inspection pair's track.
- Ignores indirect routes for classification unless the direct track is present.
- Does not account for multiple button presses or track dependencies.