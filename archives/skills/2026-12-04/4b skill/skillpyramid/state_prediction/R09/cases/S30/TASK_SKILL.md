# Track Toggle K3 Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE pair) based on current state and toggle logic.

## Possible Strategies
1. Check if BE track exists in current state
2. Apply K3 button press toggle (remove BE if present)
3. Generate updated track map by excluding BE

## Retrieved Lessons
- K3 toggles BE track presence (state-prediction-r09-h12)
- Current state includes BE track (initial observation)
- Toggle operation depends on current state (state-prediction-r09-h08)

## Execution Checklist
1. Confirm BE track exists in current tracks: YES (BE is in [AB, AE, BC, BD, BE, CD, CE, DE])
2. Apply K3 button press: Toggles BE track
3. Generate new track map: Remove BE from current list

## Cautions
- Toggle operation depends on current state; verify BE presence before pressing
- Button press may have broader effects in some states (unresolved cases)
- Current observation overrides any pre-defined command sequences

Current observations and environment feedback always override this skill.