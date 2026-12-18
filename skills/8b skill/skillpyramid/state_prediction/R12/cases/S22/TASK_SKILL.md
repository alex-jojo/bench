# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing the inspection pair's pre-press relationship and applying toggle rules.

## Possible Strategies
1. Identify the inspection pair for the button (K3: BE)
2. Determine the pre-press relationship (direct/indirect/disconnected) between the inspection pair stations
3. Apply the toggle operation based on the relationship
4. Predict the resulting track configuration

## Retrieved Lessons
- **K3 (BE) Toggle Rule**: Pressing K3 toggles the BE track (state-prediction-r12-h12). If BE exists, it is removed; if absent, it is added.
- **Relationship Classification**: Direct relationship means a direct track exists between the stations (state-prediction-r12-h02).
- **Track Removal**: When BE is directly connected, pressing K3 removes the BE track (state-prediction-r12-h10).

## Execution Checklist
1. **Check Current Tracks**: Confirm BE is present in the initial observation.
2. **Determine Relationship**: Since BE is directly connected, the pre-press relationship is **direct**.
3. **Apply Toggle Operation**: Pressing K3 removes the BE track.
4. **Predict New Tracks**: Remove BE from the current tracks, keeping all other tracks unchanged.

## Cautions
- Assumes consistent button behavior; verify pre-press track existence.
- If BE is absent, the toggle would add it instead. Current observation shows BE is present.

Current observations and environment feedback always override this skill.