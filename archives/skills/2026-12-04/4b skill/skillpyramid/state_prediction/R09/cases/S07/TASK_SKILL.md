# Toggle BE Track

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) and classify the station pair BE before the press.

## Possible Strategies
1. **Check current track state of BE**: Determine if BE is present or absent in the current track map.
2. **Toggle BE track**: If BE is absent, add it; if present, remove it.
3. **Classify BE pair**: Based on the track state before the press, determine if BE is direct, indirect, or disconnected.

## Retrieved Lessons
- **Track Toggle Mechanism**: Pressing K3 (BE) toggles the presence of the BE track (state-prediction-r09-h12).
- **State Transition Rules**: The classification of BE depends on the current track map (state-prediction-r09-h08).

## Execution Checklist
1. **Inspect current track state of BE**: 
   - Current tracks: AC, AD, AE, BD, CE, DE. BE is **not present**.
2. **Classify BE pair before press**:
   - No direct track between B and E.
   - B is connected to C and D; E is connected to A and D. No indirect path exists.
   - **Classification**: Disconnected.
3. **Toggle BE track**:
   - Since BE is absent, add it to the track map.
4. **Verify final track state**:
   - Final tracks: AC, AD, AE, BD, BE, CE, DE. BE is now present.

## Cautions
- The same button press (K3) always toggles the BE track, regardless of other tracks.
- Track presence depends on the current state of the network. Other tracks may be affected in edge cases, but the primary effect is on BE.
- Always verify the final track state to ensure the toggle was applied correctly.