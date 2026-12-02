# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (AB) based on the initial state and the button's fixed edit action.

## Possible Strategies
1. **Identify K1's Effect**: Pressing K1 toggles the presence of the track between stations A and B. Since AB is present in the initial state, it will be removed.
2. **Apply the Edit**: Remove AB from the initial track list.
3. **Verify Connectivity**: Confirm the resulting connectivity of stations after the edit.

## Retrieved Lessons
- **Toggle Rule**: K1 (AB) toggles the presence of AB. Since AB is present, it is removed (state-prediction-r10-h10).
- **Consistency**: The same button action (remove AB) is applied regardless of current state (state-prediction-r10-h16).

## Execution Checklist
- **Current State Check**: Confirm AB is present in the initial track list.
- **Button Action**: Remove AB from the track list.
- **Result Verification**: Ensure the resulting track map excludes AB and includes all other tracks.

## Cautions
- **Environment Feedback**: Current observations may override the skill's logic. If AB is not present, the button may add it instead.
- **Inconsistencies**: Some trajectories show anomalies (e.g., adding BD instead of AB), but the problem states the same button always edits the same track. Follow the stated rule unless overridden by environment feedback.

Current observations and environment feedback always override this skill.