# Track Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press based on the inspection pair's pre-press relationship state (direct/indirect/disconnected)

## Possible Strategies
1. Identify inspection pair (BE for K3)
2. Determine pre-press relationship state using connectivity analysis
3. Apply rule-based toggle operation based on button and relationship state
4. Update track map with single edit while preserving all other tracks

## Retrieved Lessons
- Direct relationships (track present) for K1 and K3 are reliably removed (state-prediction-r01-h01)
- Indirect relationships for K3 show removal of auxiliary tracks that form existing paths (state-prediction-r01-h01, state-prediction-r01-h07)
- Track modifications apply only to the inspection pair's connection or auxiliary tracks in indirect cases

## Execution Checklist
1. Identify inspection pair BE for K3
2. Check for direct BE track (none present)
3. Check for indirect connectivity:
   - B connected to D (BD)
   - D connected to E (DE)
   - Therefore, indirect connection through B-D-E
4. Apply rule for K3 on indirect relationship:
   - Remove auxiliary track DE that forms the indirect path
5. Preserve all other tracks: AB, AD, BC, BD, CE

## Cautions
- Rule table not provided; assumes consistent toggle patterns across states
- May misinterpret indirect connection paths if multiple routes exist
- Does not handle cases where multiple auxiliary tracks could be modified

Current observations and environment feedback always override this skill.