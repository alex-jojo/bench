# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) and classify the connection status of stations B and E as direct, indirect, or disconnected.

## Possible Strategies
1. **Analyze Current Tracks**: Check the presence of the BE track and other connecting tracks.
2. **Determine Button Effect**: Pressing K3 toggles the BE track. If present, it is removed; if absent, it is added.
3. **Classify Connection Status**: After the track modification, assess if B and E are directly connected, indirectly connected, or disconnected.

## Retrieved Lessons
- **Track Toggle Rule**: Pressing K3 toggles the BE track. If present, it is removed; if absent, it is added (state-prediction-r05-h18).
- **Connection Classification**: Stations are classified as direct (direct track), indirect (connected via intermediaries), or disconnected (no route) (state-prediction-r05-h12).
- **State-Dependent Effects**: Button effects depend on the current track state (state-prediction-r05-h03).

## Execution Checklist
1. **Current Tracks**: Before pressing K3, BE is present (AB, AE, BC, BD, BE, CE, DE).
2. **Button Press Effect**: Pressing K3 removes BE, resulting in tracks: AB, AE, BC, BD, CE, DE.
3. **Connection Status**: After removal, B and E are connected via A (B-A-E), C (B-C-E), or D (B-D-E). Thus, BE is classified as **indirect**.

## Cautions
- Button press effects depend on the current track state. Verify that the same button always applies consistent edits.
- The classification of connection status must be based on the updated track map after the press.
- Current observations and environment feedback always override this skill.