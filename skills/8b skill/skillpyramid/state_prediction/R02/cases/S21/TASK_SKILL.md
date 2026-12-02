# Button Press Track Prediction and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the connectivity state of the assigned pair before the press.

## Possible Strategies
1. **Identify Target Track**: Use `inspection_pairs` to determine the track associated with the pressed button (K1: AB).
2. **Check Current State**: Verify if the track (AB) exists in `current_tracks`.
3. **Execute Toggle**: Remove AB if present, or add it if absent (based on the button press).
4. **Classify Connectivity**: Before the toggle, determine if the pair is directly connected (track exists), indirectly connected (path via other tracks), or disconnected.

## Retrieved Lessons
- **Track Toggle Logic**: Pressing K1 toggles the AB track (remove if present, add if absent). This is consistent across all recorded steps.
- **Connectivity Classification**: Before the toggle, AB is directly connected (track exists). No indirect path is needed since the direct track is already present.
- **State Validation**: After toggling, the track AB will be removed, and the new map will exclude it.

## Execution Checklist
- **Verify Initial Tracks**: Confirm AB is present in the current tracks.
- **Toggle Track**: Remove AB from the track list.
- **Classify Before Press**: Since AB exists, classify as "direct".
- **Predict Post-Press Map**: The new track list will exclude AB.

## Cautions
- Assumes the toggle behavior is consistent and the initial state is accurate.
- Connectivity classification depends solely on the pre-press state.
- No indirect paths are needed for classification if the direct track exists.

Current observations and environment feedback always override this skill.