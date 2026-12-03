# Predict Track Relationship After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the relationship (direct, indirect, disconnected) between stations after toggling a track via a button press, using inspection pairs and current track state.

## Possible Strategies
1. Identify the button press and its assigned station pair (K3 → BE).
2. Toggle the track between the inspection pair (remove BE since it exists in current tracks).
3. Analyze connectivity between the stations using remaining tracks:
   - Direct: Track exists
   - Indirect: Stations connected via other tracks
   - Disconnected: No path exists
4. Classify based on updated track state.

## Retrieved Lessons
- **Track Toggling**: K3 toggles the BE track (remove it as it exists in current tracks).
- **Connectivity Analysis**: After removing BE, check for alternative paths between B and E using remaining tracks (AB, AE, BC, BD, CE, DE).
- **Classification Rules**: 
  - Direct: Track exists (BE is removed, so not applicable).
  - Indirect: Stations connected via other tracks (B → A → E, B → C → E, B → D → E).
  - Disconnected: No path exists (not the case here).

## Execution Checklist
- **Input Validation**: Confirm current tracks include BE (yes).
- **Track Toggle**: Remove BE track (K3 press).
- **Connectivity Check**: 
  - B connected to A (AB), C (BC), D (BD).
  - E connected to A (AE), C (CE), D (DE).
  - Multiple paths exist between B and E (e.g., B → A → E, B → C → E).
- **Classification**: Indirect (no direct track, but connected via other stations).

## Cautions
- Ensure only the inspection pair track (BE) is modified.
- Verify alternative paths exist for indirect connections.
- No unintended track modifications occur.

Current observations and environment feedback always override this skill.