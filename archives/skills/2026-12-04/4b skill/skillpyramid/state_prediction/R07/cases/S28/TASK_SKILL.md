# Track State Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K2 (CD) and classify the CD pair's pre-press connectivity (direct, indirect, disconnected).

## Possible Strategies
1. **Track Toggle Logic**: Pressing K2 toggles the presence of the CD track. If CD is not present, it is added; if present, it is removed.
2. **Connectivity Classification**: Determine if CD is directly connected (track exists), indirectly connected (via other tracks), or disconnected (no connection).

## Retrieved Lessons
- **Track Toggle**: K2 toggles the CD track based on its current state (state-prediction-r07-h17).
- **Connectivity Check**: CD is indirectly connected via BC-BD (state-prediction-r07-h12).

## Execution Checklist
1. **Check CD Presence**: Confirm CD is not present in the current track map (before pressing K2).
2. **Toggle CD Track**: Add CD to the track map (since it is absent).
3. **Verify Connectivity**:
   - After adding CD, CD is directly connected (direct).
   - Before pressing K2, CD is indirectly connected via BC-BD (indirect).

## Cautions
- The same button action (K2) always toggles the CD track consistently.
- Connectivity depends on existing tracks; indirect connections may exist even without a direct track.
- Anomalies (e.g., unrelated track modifications) are rare and not part of the core mechanism.