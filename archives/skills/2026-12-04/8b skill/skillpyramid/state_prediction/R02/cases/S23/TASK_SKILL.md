# Track State Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the relationship between the inspection pair before the toggle.

## Possible Strategies
1. **Verify Initial Track State**: Check if the track for the inspection pair (AB for K1) exists in the current tracks.
2. **Apply Button Press**: Toggle the track's presence (remove if present, add if absent).
3. **Classify Relationship**: Determine if the pair is directly connected, indirectly connected, or disconnected based on the pre-press map state.

## Retrieved Lessons
- **Track Toggle Logic**: Use the `track-toggle-and-connectivity-classification` skill to handle track addition/removal and connectivity classification.
- **Pre-Press Classification**: The classification depends solely on the map state **before** the toggle, using BFS/DFS for indirect path detection.

## Execution Checklist
1. **Check Current Tracks**: Confirm AB is present in the initial tracks.
2. **Toggle Track**: Remove AB since it exists (K1 toggles AB).
3. **Classify Before Press**: 
   - **Direct**: Track exists (AB is present).
   - **Indirect**: No direct track but connected via other routes (not applicable here).
   - **Disconnected**: No path exists (not applicable here).
4. **Predict Post-Press State**: AB is removed, so tracks become AC, AD, AE, BC, BD, BE, CE, DE.

## Cautions
- Assumes consistent button press behavior (K1 toggles AB).
- Classification is based solely on pre-press state; post-press changes are not considered in the classification.
- Verify initial track state to avoid errors in toggle logic.