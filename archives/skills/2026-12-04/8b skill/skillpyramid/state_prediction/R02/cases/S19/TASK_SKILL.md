# Track State Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map and classify the relationship between an inspection pair before a button press, considering track toggling and network connectivity.

## Possible Strategies
1. **Pre-Press Analysis**: 
   - Check if the inspection pair's track exists in current_tracks.
   - Use BFS/DFS to determine connectivity (direct/indirect/disconnected) before the toggle.
2. **Track Toggle**: 
   - Add the track if absent or remove it if present based on inspection_pairs.
3. **Post-Press Prediction**: 
   - Update the track state and predict the complete map after the toggle.

## Retrieved Lessons
- **Track Toggle Logic**: Buttons toggle tracks between assigned pairs (e.g., K2 toggles CD). This is handled by the `track-toggle-and-connectivity-classification` skill.
- **Connectivity Classification**: Before toggling, classify relationships as direct (track exists), indirect (connected via other tracks), or disconnected (no path). This requires BFS/DFS on the current network.
- **State Preservation**: Only the inspection pair's track is modified; all other tracks remain unchanged.

## Execution Checklist
1. **Verify Current Tracks**: Confirm the inspection pair's track (e.g., CD for K2) is absent from `current_tracks`.
2. **Check Indirect Connectivity**: 
   - For CD: 
     - C is connected to A (AC), B (BC), and E (CE).
     - D is connected to A (AD), B (BD), and E (DE).
     - Indirect paths exist via A (C-A-D) or B (C-B-D).
3. **Classify Relationship**: Since no direct track exists but indirect paths are present, classify as **indirect**.
4. **Apply Button Press**: Toggle CD track (add it to the map).
5. **Predict Post-Press Map**: 
   - Updated tracks: AB, AC, AD, BC, BD, CE, DE, **CD**.
   - Classification result: **indirect** (before press), **direct** (after press).

## Cautions
- **Pre-Press Only**: Connectivity classification must use the map state **before** the toggle.
- **Indirect Paths**: Even if multiple indirect routes exist (e.g., C-A-D or C-B-D), classification remains **indirect**.
- **No Side Effects**: Only the inspection pair's track is modified; other tracks remain unchanged.

Current observations and environment feedback always override this skill.