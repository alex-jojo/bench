# Track State Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press, applying toggle logic based on the inspection pair's pre-press relationship classification (direct/indirect/disconnected).

## Possible Strategies
1. **Classify Relationship**: Determine if the inspection pair (AB for K1) is direct, indirect, or disconnected in the initial state.
2. **Apply Toggle**: Based on the relationship classification, remove the direct track or add it if absent (for direct relationships). For indirect/disconnected, add the direct track.
3. **Preserve Other Tracks**: Ensure no modifications are made to tracks outside the inspection pair.

## Retrieved Lessons
- From **state-prediction-r12-h03**: K1 toggles tracks based on the inspection pair's relationship state. When AB is direct (present), pressing K1 removes it.
- From **state-prediction-r12-h02**: K1 removes AB when present (confirmed in trajectory H02).
- From **state-prediction-r12-h13**: K1's behavior is inconsistent in some contexts but should follow the relationship-based toggle rule here.

## Execution Checklist
1. **Classify AB Relationship**:
   - Check if AB is present (direct), connected via other stations (indirect), or completely disconnected.
   - In the initial state, AB is present → **direct**.
2. **Apply Toggle for K1 (AB)**:
   - Since AB is direct, remove it from the track map.
3. **Preserve All Other Tracks**:
   - Keep AC, AD, AE, BC, BD, BE, CD unchanged.

## Cautions
- Relationship classification must be accurate before applying toggle logic.
- Same button may have different effects in different states (e.g., K1 may affect other tracks in some contexts, but not here).
- Do not assume K1 affects tracks outside AB unless explicitly required by the relationship toggle rule.

Current observations and environment feedback always override this skill.