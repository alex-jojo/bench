# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 and classify the connectivity of station pair BE based on the pre-press state.

## Possible Strategies
1. **Identify the track for K3**: K3 is assigned to BE, so pressing it toggles the BE track.
2. **Check current track state**: BE is already present in the initial tracks.
3. **Classify connectivity pre-press**: Determine if BE is direct, indirect, or disconnected before the toggle.

## Retrieved Lessons
- Use track toggling to modify the map and analyze resulting connectivity.
- Classification depends strictly on pre-press state, not post-press outcomes.
- Indirect connections require alternative paths, not direct tracks.

## Execution Checklist
- **Verify current tracks**: Confirm BE exists in the initial state.
- **Classify BE pre-press**: 
  - Direct: BE track exists.
  - Indirect: No direct track but connected via other paths (e.g., B-C-E or B-D-E).
  - Disconnected: No path exists.
- **Toggle BE track**: Remove BE since it is present.

## Cautions
- The classification is strictly based on the pre-press state.
- Ensure no alternative paths are overlooked when determining indirect connections.
- Track removal may affect connectivity for other pairs, but this analysis focuses solely on BE.

Current observations and environment feedback always override this skill.