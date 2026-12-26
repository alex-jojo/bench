# Predict Track Toggling

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by toggling the track for the assigned station pair.

## Possible Strategies
1. Identify the station pair associated with the pressed button (K3: BE).
2. Check if the track between the pair (BE) is currently present in the track map.
3. Toggle the track's presence (remove if present, add if absent).
4. Generate the updated track list by preserving all other tracks.

## Retrieved Lessons
- **Button-Pair Toggling**: Pressing a button associated with a pair (e.g., K3: BE) toggles the presence of the track between the two stations in the pair.
- **Track State Management**: The state of the track (present/absent) determines the outcome of the button press.

## Execution Checklist
- **Step 1**: Map the button to its station pair (K3 → BE).
- **Step 2**: Check if the track BE is present in the current track list.
- **Step 3**: Toggle the track's presence (remove BE if present).
- **Step 4**: Generate the updated track list by excluding BE.

## Cautions
- Button effects depend on the current track state; verify the pair's presence before toggling.
- The same button and relationship always select the same edit, but other track modifications may occur due to environmental factors.
- Current observations and environment feedback always override this skill.