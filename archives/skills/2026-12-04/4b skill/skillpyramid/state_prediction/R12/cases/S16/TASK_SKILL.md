# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 and classify the relationship between stations A and B post-press.

## Possible Strategies
1. **Determine K1's effect**: Check if pressing K1 adds or removes the AB track based on its current presence.
2. **Update the track map**: Remove AB if it exists, or add it if it doesn't.
3. **Classify AB's relationship**: Check if A and B are directly connected, indirectly connected, or disconnected.

## Retrieved Lessons
- **K1 (AB) toggles the track**: Pressing K1 adds/removes the AB track based on its current state (state-prediction-r12-h13).
- **State dependency**: The button's effect may depend on the current map state (state-prediction-r12-h09).
- **Indirect connectivity**: If AB is removed, check for alternative paths (state-prediction-r12-h12).

## Execution Checklist
1. **Check current tracks**: AB is present in the initial state (before pressing K1).
2. **Apply K1's effect**: Remove AB (since it is present).
3. **Update track list**: Remove AB from the tracks.
4. **Verify connectivity**: A is connected to D and E; B is connected to D and E. Thus, A and B remain indirectly connected via D or E.

## Cautions
- **Consistency constraint**: The same button and relationship always select the same edit, so K1 must toggle AB's presence.
- **State dependency**: Ensure the current track state is accurately reflected before applying the button press.
- **Indirect paths**: Even if AB is removed, alternative routes (like A-D-B or A-E-B) may keep A and B connected.

Current observations and environment feedback always override this skill.