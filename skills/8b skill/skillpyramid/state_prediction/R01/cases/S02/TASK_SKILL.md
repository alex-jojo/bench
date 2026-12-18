# Track Map Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 and classify the pre-press relationship between stations C and D.

## Possible Strategies
1. Verify current presence/absence of CD track
2. Classify CD relationship (direct/indirect/disconnected) using track connectivity rules
3. Apply K2's toggle operation to CD track
4. Predict resulting track configuration and connectivity

## Retrieved Lessons
- **K2 (CD) Toggle Rule**: Always removes CD if present, adds if absent (confirmed by trajectory observations)
- **Pre-Press Relationship Check**: Use track-presence-and-connectivity-checker to classify based on current tracks
- **Connectivity Analysis**: With current tracks [AB, AC, AD, BD, BE, CD, CE], CD is directly connected

## Execution Checklist
- **Verify CD Presence**: Confirm CD exists in initial tracks
- **Classify Relationship**: Direct (CD track exists)
- **Apply K2 Edit**: Remove CD track
- **Predict New Map**: Tracks become [AB, AC, AD, BD, BE, CE]
- **Post-Press Classification**: Indirect (connected via A)

## Cautions
- Assumes consistent toggle behavior for K2
- Requires accurate initial state verification
- Connectivity changes depend on remaining tracks

Current observations and environment feedback always override this skill.