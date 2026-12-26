# Track Map Prediction for K3 (BE)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) and classify the relationship between stations B and E before the press.

## Possible Strategies
1. **Determine the current state of BE**: Check if BE is present in the initial tracks.
2. **Toggle BE**: Pressing K3 adds or removes BE based on its current presence.
3. **Classify BE's relationship**: Determine if BE is direct, indirect, or disconnected before the press.

## Retrieved Lessons
- **Toggle Behavior**: Pressing K3 toggles the presence of BE. If BE is present, it is removed; if absent, it is added (state-prediction-r12-h13).
- **State-Dependent Effects**: The button's effect depends on the current track configuration (state-prediction-r12-h09).
- **Direct Connection**: If BE is present, it is a direct track; if absent, it is disconnected (state-prediction-r12-h12).

## Execution Checklist
- **Current Tracks**: Check if BE is in the initial track list.
- **Toggle BE**: Remove BE if it is present; add it if it is absent.
- **Classify BE**: 
  - If BE is present: Direct (connected by a direct track).
  - If BE is absent: Disconnected (no direct or indirect track).

## Cautions
- Button effects may depend on the current track configuration. Verify the presence of BE before toggling.
- The initial observation shows BE is present, so pressing K3 will remove it.
- The final track map excludes BE, and the classification of BE before the press is direct.

Current observations and environment feedback always override this skill.