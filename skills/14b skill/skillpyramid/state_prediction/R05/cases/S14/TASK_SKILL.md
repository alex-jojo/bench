# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a button press for inspection pairs (AB/CD/BE) by toggling the track between the pair based on their pre-press relationship state.

## Possible Strategies
1. Identify the inspection pair for the pressed button (K3 → BE)
2. Check if the pair's track exists in current tracks (BE is present)
3. Toggle the track's presence (remove BE if direct, add BE if disconnected/indirect)
4. Classify the pre-press relationship state (direct, indirect, disconnected)
5. Generate the new track map with the toggle applied

## Retrieved Lessons
- Button press effects follow a toggle pattern: direct → remove, disconnected/indirect → add (state-prediction-r05-h01)
- K3 (BE) may add CE instead of BE when BE is disconnected (state-prediction-r05-h07)
- Core track toggling logic is handled by toggle-inspection-pair-track (state-prediction-r05-h01)

## Execution Checklist
1. Confirm inspection pair for K3 is BE
2. Check current tracks for BE presence (BE is in ["AB", "AC", "AE", "BC", "BD", "BE", "CD"])
3. Apply toggle logic: remove BE (direct connection)
4. Generate new track map: ["AB", "AC", "AE", "BC", "BD", "CD"]
5. Classify pre-press relationship as "direct"

## Cautions
- Same button may have different effects based on initial state
- K3 might add intermediate tracks (like CE) when BE is disconnected, but not in this case
- Verify current track presence before toggling to avoid errors

Current observations and environment feedback always override this skill.