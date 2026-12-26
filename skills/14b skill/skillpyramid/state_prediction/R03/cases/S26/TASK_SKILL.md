# Track Modification Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1-K3) based on the pre-press relationship (direct/indirect/disconnected) of the button's assigned inspection pair.

## Possible Strategies
1. Classify the inspection pair's relationship (direct/indirect/disconnected)
2. Apply rule-based edit to target track based on button and relationship
3. Maintain all other tracks unchanged

## Retrieved Lessons
- **state-prediction-r03-h02**: When K1 (AB) is direct, pressing K1 removes a track connected to A or B (e.g., AD). This was observed in trajectory H02 step 2.
- **track-modification-abstract-r03**: Direct relationships trigger removal of the inspection pair's track or a connected track. Indirect relationships remove tracks from the indirect path. Disconnected relationships add tracks connecting one station to another.

## Execution Checklist
1. **Classify AB relationship**:
   - Direct: AB track exists (present in before list)
   - Indirect: AB not directly connected but reachable via other stations
   - Disconnected: No path between A and B

2. **Apply K1 rule**:
   - For **direct** AB: Remove a track connected to A or B (e.g., AD)
   - For **indirect** AB: Remove a track from the indirect path
   - For **disconnected** AB: Add a track connecting A or B to another station

3. **Modify map**:
   - Remove AD from the track list (based on h02 evidence)
   - Keep all other tracks unchanged

## Cautions
- Rule table not provided; assumes consistent button+relationship mapping
- Environment feedback may override assumptions about edit operations
- Specific track to remove may vary by state, but h02 provides a concrete example (AD removal for direct AB)

Current observations and environment feedback always override this skill.