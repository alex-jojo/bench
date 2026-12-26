# Track Toggle and Connectivity Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after toggling an inspection pair track and classify the relationship between the pair before the toggle.

## Possible Strategies
1. **Identify Inspection Pair**: Extract the station pair (AB for K1) from `inspection_pairs`.
2. **Toggle Track**: Remove AB if present, add it if absent.
3. **Classify Connectivity**: Determine if AB is directly connected, indirectly connected, or disconnected based on pre-press state.

## Retrieved Lessons
- **Track Toggle Logic**: Use the `track-toggle-and-connectivity-classification` skill to handle track addition/removal and classification.
- **Connectivity Classification**: Direct if track exists; indirect if connected via other routes; disconnected if no path exists.

## Execution Checklist
- **Current Tracks**: AB, AC, AD, AE, BC, BD, BE, CE
- **Button Press**: K1 (AB)
- **Toggle Track**: AB is present → remove it
- **Classify Before Press**: AB is directly connected (track exists)
- **Post-Toggle Tracks**: AC, AD, AE, BC, BD, BE, CE

## Cautions
- Ensure no other tracks are modified.
- Verify classification based solely on pre-press state.
- Assume undirected, unique tracks (no parallel connections).

Current observations and environment feedback always override this skill.