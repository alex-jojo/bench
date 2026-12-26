# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (inspection pair CD) based on the pre-press relationship between C and D

## Possible Strategies
1. Classify CD's relationship in the initial state (direct/indirect/disconnected)
2. Apply K2's rule for that relationship type
3. Modify the track map accordingly while preserving all other tracks

## Retrieved Lessons
- From state-prediction-r06-h11: When CD is *direct* (track CD exists), pressing K2 adds **BC**
- From state-prediction-r06-h13: K2 modifies tracks connected to C or D based on CD's relationship state
- From state-prediction-r06-h03: K2's actions depend on whether C-D are directly connected, indirectly connected, or disconnected

## Execution Checklist
1. **Classify CD relationship**:
   - Check if CD track exists (direct)
   - If CD exists, relationship is *direct*
   - If CD doesn't exist but C-D are connected through other stations, relationship is *indirect*
   - If no path exists between C and D, relationship is *disconnected*

2. **Apply K2 rule for direct relationship**:
   - Add track **BC** to the map (based on h11 rule)

3. **Preserve all other tracks**:
   - Keep AB, AC, AD, BD, BE, CD, CE, DE unchanged

## Cautions
- Rules for K2 when CD is direct are based on limited trajectory evidence (H11)
- No rule exists for K2 when CD is already direct and BC might already exist
- Environment feedback may override inferred rules if BC already exists in the map

Current observations and environment feedback always override this skill.