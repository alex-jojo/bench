# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (AB) and classify the relationship between stations A and B post-action.

## Possible Strategies
1. **Determine Button Effect**: Pressing K1 toggles the presence of the direct track between A and B. If present, remove it; if absent, add it.
2. **Modify Track Map**: Apply the toggle to the current tracks, removing AB if it exists.
3. **Classify Relationship**: Check if A and B are directly connected, indirectly connected, or disconnected after the change.

## Retrieved Lessons
- **Toggle Logic**: K1 consistently toggles the track between A and B (state-prediction-r10-h05).
- **Connectivity Rules**: Stations are classified as direct (direct track), indirect (connected via others), or disconnected (no route) based on the post-action map (state-prediction-r10-h13).
- **State Dependency**: Button effects depend on the current track configuration (state-prediction-r10-h16).

## Execution Checklist
1. **Check Current State**: Confirm AB is present in the initial tracks.
2. **Apply Toggle**: Remove AB from the track map.
3. **Verify Connectivity**: 
   - If AB is removed, check if A and B are connected via other tracks (e.g., AC/AD/AE, BC/BD/BE, CE).
   - If no direct track exists but indirect routes exist, classify as "indirect".
   - If no routes exist, classify as "disconnected".
4. **Final Classification**: Determine the relationship between A and B after the toggle.

## Cautions
- **Consistency Assumption**: Assumes K1 consistently toggles AB. If environment feedback contradicts this, adjust accordingly.
- **Indirect Connections**: Ensure all possible indirect routes are checked (e.g., A-C-B, A-D-B, A-E-B).
- **State Dependency**: Button effects may vary if the track map has special configurations (e.g., multiple indirect paths).

Current observations and environment feedback always override this skill.