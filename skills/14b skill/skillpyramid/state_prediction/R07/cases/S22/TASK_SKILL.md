# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track configuration changes after a single button press, focusing on inspection pair relationships (direct/indirect/disconnected).

## Possible Strategies
1. Analyze current track configuration for the inspection pair (BE for K3)
2. Classify initial relationship (direct/indirect/disconnected)
3. Apply toggle operation based on relationship type:
   - Direct: Remove the inspection pair's track (BE)
   - Indirect/Disconnected: Add the inspection pair's track (BE)
4. Generate new track configuration while preserving all other tracks

## Retrieved Lessons
- **state-prediction-r07-h11** confirms the primary rule: Toggle the inspection pair's track based on its relationship (remove if direct, add if indirect/disconnected)
- **state-prediction-r07-h19** provides specific evidence that K3 toggles BE (adds when disconnected, removes when direct)
- **state-prediction-r07-h09** suggests contextual variations where buttons may affect adjacent tracks, but this is secondary to the primary toggle rule

## Execution Checklist
1. Verify initial relationship between B and E:
   - Current tracks include BE → relationship is **direct**
2. Apply K3 press:
   - Remove BE track (per h11 and h19 rules)
3. Preserve all other tracks (AB, AE, BC, BD, CE, DE)
4. Final track configuration: [AB, AE, BC, BD, CE, DE]

## Cautions
- Relationship classification depends on current track state (BE presence indicates direct)
- Same button may have different effects in different states (contextual variations exist but are secondary)
- Prioritize primary toggle rule over less-consistent contextual effects

Current observations and environment feedback always override this skill.