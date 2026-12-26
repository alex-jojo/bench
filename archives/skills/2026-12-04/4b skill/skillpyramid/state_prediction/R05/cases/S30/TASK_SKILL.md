# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) and classify the station pair BE before the press.

## Possible Strategies
1. **Classify BE's relationship**: Check if BE is directly connected (track present), indirectly connected (connected via other stations), or disconnected (no route).
2. **Apply K3's edit**: Toggle the presence of the track between B and E (add if absent, remove if present).
3. **Generate updated track map**: Remove BE if present, or add it if absent.

## Retrieved Lessons
- **Button Consistency**: K3 (BE) toggles the track between B and E. If present, it is removed; if absent, it is added (state-prediction-r05-h12).
- **Track Classification**: Direct connection exists if BE is present in the current track map (state-prediction-r05-h16).
- **State-Dependent Effects**: The button's effect depends on the current track state (state-prediction-r05-h03).

## Execution Checklist
1. **Check current tracks**: BE is present in the initial track list (AB, AE, BC, BD, BE, CD, CE, DE).
2. **Classify BE**: Since BE is directly connected (track present), classify as **direct**.
3. **Apply K3's edit**: Remove BE from the track map.
4. **Generate updated track map**: Exclude BE from the list of tracks.

## Cautions
- **Button Consistency**: K3 always toggles the track between B and E. If BE is present, it is removed.
- **Track State Dependency**: The effect of pressing K3 depends on whether BE is currently present.
- **Environmental Feedback**: Current observations override any assumptions about track states.

Current observations and environment feedback always override this skill.