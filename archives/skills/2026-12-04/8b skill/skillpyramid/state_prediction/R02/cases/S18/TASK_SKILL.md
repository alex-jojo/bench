# Track Toggle and Connectivity Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after a button press and classify the relationship between stations in the inspection pair before the toggle.

## Possible Strategies
1. **Identify Target Track**: Use `inspection_pairs` to determine the track affected by the button press (K1: AB).
2. **Check Current State**: Verify if the track (AB) exists in `current_tracks`.
3. **Toggle Track**: Remove AB if present, add it if absent.
4. **Classify Relationship**: Before toggling, assess if AB has a direct track, indirect path via other stations, or is disconnected.

## Retrieved Lessons
- **Track Toggle Logic**: Use the `track-toggle-and-connectivity-classification` skill to handle track addition/removal and connectivity analysis.
- **Pre-Press Classification**: Ensure classification is based on the map state **before** the toggle (as per `state-prediction-r02-h06`).
- **Connectivity Rules**: Direct connection exists if the track is present; indirect if connected via other tracks; disconnected otherwise.

## Execution Checklist
- **Current Tracks**: AB, AC, AD, AE, BC, BD, BE, DE
- **Button Press**: K1 (toggles AB)
- **Track Toggle**: AB is present → remove it
- **Classification Before Press**: 
  - AB track exists → **direct**
  - No need for BFS/DFS since direct track is present

## Cautions
- **Pre-Press State**: Classification depends solely on the map state **before** the toggle.
- **Track Removal**: Ensure AB is removed from the track list after pressing K1.
- **Indirect Paths**: Only relevant if the direct track is absent (not applicable here).

Current observations and environment feedback always override this skill.