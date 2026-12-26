# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) based on the inspection pair relationship (direct/indirect/disconnected) and toggle logic.

## Possible Strategies
1. **Identify Inspection Pair**: Use `inspection_pairs` to determine the stations affected by the button press.
2. **Classify Relationship**: Check if the inspection pair has a direct track, is connected indirectly, or is disconnected.
3. **Apply Toggle Logic**:
   - **Direct**: Remove the direct track.
   - **Indirect/Disconnected**: Add a track between the pair (with exceptions noted in retrieved skills).
4. **Preserve Other Tracks**: Ensure all tracks not involved in the toggle remain unchanged.

## Retrieved Lessons
- **state-prediction-r12-h03**: K3 adds BD when BE is disconnected, but this may not apply when BE is already direct.
- **state-prediction-r12-h07**: K3 removes BD when BE is indirectly connected (B-D-E), but adds BD when BE is disconnected.
- **state-prediction-r12-h02**: K3 behavior is inconsistent, sometimes adding unrelated tracks like AD or BD.

## Execution Checklist
1. **Current Tracks**: Start with the given tracks: AB, AC, AE, BC, BD, BE, CD.
2. **Button Press**: K3 (BE pair).
3. **Relationship Check**:
   - BE is a direct track (present in the current map).
4. **Toggle Action**:
   - Since BE is direct, pressing K3 should remove BE.
5. **Final Map**:
   - Remove BE from the list of tracks.
   - All other tracks remain unchanged.

## Cautions
- K3 may add unrelated tracks (like BD) in some scenarios, but this depends on the pre-press relationship state.
- Same button can have different effects based on the current track configuration.
- Always verify the pre-press relationship state before applying toggle logic.

Current observations and environment feedback always override this skill.