# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K1 (AB) and classify the station pair AB before the press.

## Possible Strategies
1. Identify the inspection pair (AB) associated with K1.
2. Check if the track AB exists in the current map. If it does, remove it; if not, add it.
3. Analyze the updated map to determine the connection status of AB after the toggle.
4. Classify AB as direct, indirect, or disconnected based on the new map state.

## Retrieved Lessons
- **state-prediction-r07-h16**: Track toggling logic for inspection pairs (AB, CD, BE) reverses the presence of the track between the pair.
- **state-prediction-r07-h17**: Pair-specific state analysis confirms direct/indirect/disconnected classifications based on track connectivity.
- **state-prediction-r07-h02**: Toggle-based prediction framework ensures consistency in button press effects across states.

## Execution Checklist
1. **Identify inspection pair**: K1 corresponds to AB.
2. **Check current track status**: AB is present (before: AB, AC, AD, AE, BC, BD, BE, DE).
3. **Toggle track**: Remove AB (since it exists).
4. **Verify connections**: After removal, A and B are connected via AC-B, AD-B, or AE-B (indirect path).
5. **Classify pair**: AB is now indirectly connected (indirect).

## Cautions
- Toggling always reverses the presence of the inspection pair's track.
- Anomalies (e.g., modifying unrelated tracks) may occur, but this case follows consistent logic.
- Always verify connections post-edit, as indirect paths may exist even after direct track removal.
- Current observations override skill predictions; adapt to real-time track states.