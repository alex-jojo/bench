# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map changes after pressing a button and classify the station pair's connectivity state before the press.

## Possible Strategies
1. Confirm the inspection pair (BE for K3) and current track state.
2. Apply the toggle action to the inspection pair's track (BE).
3. Classify the connectivity state of the inspection pair before the toggle.

## Retrieved Lessons
- **K3 (BE) Toggle Rule**: Pressing K3 toggles the BE track. If absent, it is added; if present, it is removed.
- **Connectivity Classification**: 
  - **Direct**: A direct track exists between the stations.
  - **Indirect**: Stations are connected through other stations.
  - **Disconnected**: No route connects the stations.

## Execution Checklist
- **Current Tracks**: AB, AC, AD, AE, BC, CE, DE
- **Inspection Pair**: BE (K3)
- **BE Track Status**: Absent (not in current tracks)
- **Connectivity Check**: 
  - B is connected to A (AB), C (BC)
  - E is connected to A (AE), C (CE), D (DE)
  - Indirect paths: B → A → E or B → C → E
- **Toggle Action**: Add BE track (since it is absent)
- **Post-Toggle Tracks**: AB, AC, AD, AE, BC, CE, DE, BE

## Cautions
- Ensure the toggle only affects the inspection pair's track (BE).
- Verify connectivity classification aligns with the pre-press map state.
- The same button and relationship always select the same edit (K3 toggles BE).

Current observations and environment feedback always override this skill.