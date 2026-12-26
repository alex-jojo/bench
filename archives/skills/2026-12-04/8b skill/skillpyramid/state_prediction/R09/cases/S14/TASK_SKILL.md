# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the connectivity state (direct/indirect/disconnected) of an assigned station pair based on the pre-press state.

## Possible Strategies
1. **Identify the Track to Toggle**: Use the inspection_pairs mapping to determine which track the button affects. For K3, the track is BE.
2. **Check Pre-Press State**: Confirm whether the track (BE) is currently present or absent. In the current observation, BE is present.
3. **Determine Toggle Action**: Pressing K3 will remove the BE track since it is already present.
4. **Classify Connectivity**: Analyze the pre-press state to determine the connectivity of the pair BE:
   - **Direct**: A track exists between BE (confirmed by current tracks).
   - **Indirect**: No direct track but connected via other paths (not applicable here).
   - **Disconnected**: No connection (not applicable here).

## Retrieved Lessons
- **Pre-Press State Priority**: Classification is strictly based on the state before the button press, not the post-press outcome.
- **Track Toggle Logic**: The button press adds the track if absent or removes it if present. For K3, BE is removed.
- **Connectivity Rules**: Direct connections exist if a track is present, regardless of alternative paths.

## Execution Checklist
- **Verify Current Tracks**: Confirm BE is in the pre-press state (it is).
- **Classify Connectivity**: Since BE has a direct track, classify as "direct".
- **Predict Post-Press State**: Remove BE track, resulting in no direct track between B and E. Check if indirect paths exist (e.g., B-A-E or B-C-D-E). However, the classification is only required for the pre-press state.

## Cautions
- **No Post-Press Classification**: The classification is strictly for the pre-press state. Do not consider the effect of the button press on connectivity during classification.
- **Track Toggle Consistency**: Ensure the same button-relationship mapping (K3 → BE) is applied consistently.
- **Alternative Paths**: Indirect connections require alternative routes, but the classification here is direct due to the existing BE track.

Current observations and environment feedback always override this skill.