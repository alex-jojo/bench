# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, considering the current state and predefined button actions.

## Possible Strategies
1. **Analyze Current State**: Check the current tracks to determine if the CD track is present.
2. **Determine Button Action**: Pressing K2 (CD) adds the track between C and D if not present, or removes it if present.
3. **Update Track Map**: Modify the track map based on the button's effect.

## Retrieved Lessons
- **Track State Analysis**: Use state-prediction-r10-h13 to determine if the CD pair is connected directly or indirectly.
- **Button Action Consistency**: Use state-prediction-r10-h16 to ensure K2 only affects the CD pair, not connected tracks.

## Execution Checklist
- **Current Tracks**: Check if CD is present in the initial state. If not, add it.
- **Button Action**: Press K2 to toggle the CD track. If CD is not present, it is added; if present, it is removed.
- **Final State**: Verify the updated track map includes CD if it was not present before.

## Cautions
- Button actions are consistent but depend on the current track state. Ensure CD is added if not already present.
- Discrepancies in trajectories may reflect untested edge cases or errors in the data. Follow the problem's rules that buttons always edit the assigned pair.