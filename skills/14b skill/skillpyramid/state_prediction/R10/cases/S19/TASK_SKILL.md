# Track Map Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 button, modifying the map based on the pre-press relationship between C and D.

## Possible Strategies
1. Analyze initial track configuration to determine relationship between C and D
2. Apply K2 rule for indirect relationship (connected via E)
3. Compute new track configuration by removing the track that completes the indirect path

## Retrieved Lessons
- From state-prediction-r10-h13: When K2 is pressed and CD relationship is indirect (connected via E), the action is to remove a track that's part of the indirect path (DE in example)
- From state-prediction-r10-h17: When CD is disconnected, pressing K2 removes a track connected to D (e.g., DE)
- From state-prediction-r10-h19: For K2, if CD is indirect, remove DE

## Execution Checklist
1. Verify initial tracks: AB, AC, AD, BC, BD, CE, DE
2. Determine CD relationship:
   - No direct CD track
   - C connected to E via CE
   - D connected to E via DE
   - Therefore, CD relationship is indirect (connected via E)
3. Apply K2 rule for indirect CD relationship:
   - Remove track DE (part of the indirect path between C and D)
4. Final track configuration:
   - All original tracks except DE

## Cautions
- Assumes consistent button behavior across states as observed in training data
- Requires accurate relationship classification (direct/indirect/disconnected)
- May fail if new relationship patterns emerge not covered by existing rules

Current observations and environment feedback always override this skill.