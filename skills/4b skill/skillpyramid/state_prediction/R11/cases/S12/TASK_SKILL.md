# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) and classify the station pair CD before the press.

## Possible Strategies
1. **Check Current State**: Verify if CD is present in the current track list.
2. **Toggle Track**: Press K2 to remove CD if it exists, or add it if it does not.
3. **Update Map**: Generate the new track map after the toggle.
4. **Classify Pair**: Determine the relationship (direct/indirect/disconnected) for CD before the press.

## Retrieved Lessons
- **track-toggle-by-inspection-pair**: Pressing K2 toggles the CD track. If CD is present, it is removed; if absent, it is added.
- **state-prediction-r11-h07**: Classify pairs based on direct/indirect/disconnected relationships. Direct requires a direct track, indirect requires connection via other stations.

## Execution Checklist
- **Check CD Presence**: CD is present in the current tracks (AB, AC, AD, BD, BE, CD, CE, DE).
- **Toggle CD**: Press K2 to remove CD.
- **Update Tracks**: Remove CD from the track list.
- **Classify CD Before Press**: CD has a direct track (CD), so it is classified as **direct**.

## Cautions
- **State Dependency**: The toggle action depends on the current state of CD. If CD is present, it is removed.
- **Consistency**: Ensure the button press strictly toggles the inspection pair's track as per the problem's constraints.
- **Verification**: After toggling, verify the new track map and classification align with the expected outcome.

Current observations and environment feedback always override this skill.