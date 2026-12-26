# Track Prediction After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 once, considering the pre-press relationship between stations A and B.

## Possible Strategies
1. Analyze pre-press connectivity between A and B
2. Classify relationship as direct/indirect/disconnected
3. Apply K1's rule for identified relationship
4. Generate new track configuration

## Retrieved Lessons
- From **state-prediction-r11-h15**: When K1 is pressed and AB is indirect (connected via other stations), the system adds BE to the track map.
- From **state-prediction-r11-h05**: K1 only has defined rules for direct (removes AB) and disconnected (toggles tracks connected to E) relationships, but not for indirect.
- From **state-prediction-r11-h19**: K1's effect when AB is disconnected is to remove CD, but this doesn't apply to our case.

## Execution Checklist
1. **Classify AB relationship**:
   - Direct: Track AB exists (not in current tracks)
   - Indirect: A and B are connected via other stations (A-C-B or A-D-B)
   - Disconnected: No connection (not applicable here)
   
2. **Apply K1 rule**:
   - For indirect relationship: Add BE to the track list

3. **Update track configuration**:
   - Add BE to the initial tracks: AC, AD, AE, BC, BD, CD, DE

## Cautions
- Relationship classification depends on full connectivity, not just direct tracks
- Rule application depends on consistent action-relationship mappings
- Track modifications only affect the target track identified by rules

Current observations and environment feedback always override this skill.