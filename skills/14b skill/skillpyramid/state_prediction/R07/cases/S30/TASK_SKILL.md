# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a button press based on inspection pair relationships (direct/indirect/disconnected)

## Possible Strategies
1. Identify the inspection pair for the action (K3 → BE)
2. Determine the current relationship between the pair (direct, indirect, or disconnected)
3. Apply the toggle effect based on the relationship:
   - Direct → Remove the inspection pair track (BE)
   - Indirect/Disconnected → Add the inspection pair track (BE)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- **state-prediction-r07-h11** confirms the primary rule: Toggle the inspection pair track based on its relationship state. When direct, remove the track; when indirect/disconnected, add it.
- **state-prediction-r07-h19** provides specific evidence that pressing K3 when BE is direct removes BE (as seen in H19-step3).
- **state-prediction-r07-h08** notes inconsistencies where K3 might remove other tracks (like AB) when BE is direct, but this appears to be an edge case or contextual variation.

## Execution Checklist
1. **Identify inspection pair**: K3 → BE
2. **Check current relationship**:
   - Current tracks include BE → **Direct connection**
3. **Apply toggle effect**:
   - Direct → **Remove BE**
4. **Maintain other tracks**:
   - All tracks except BE remain unchanged

## Cautions
- Button effects may vary based on the current state (e.g., K3 might remove other tracks in some contexts)
- Relationship classification (direct/indirect/disconnected) is critical for correct toggle action
- Always verify the current state before applying the rule

Current observations and environment feedback always override this skill.